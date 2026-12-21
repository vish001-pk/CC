from fastapi import FastAPI, HTTPException
from kubernetes import client, config
from kubernetes.client.rest import ApiException
from datetime import datetime
import random

from risk_engine import analyse_nodes
from placement import select_nodes

app = FastAPI(title="Risk Aware Replica Placement")

# Connect to the local Kubernetes cluster
config.load_kube_config()

v1 = client.CoreV1Api()
NAMESPACE = "risk-demo"
REPLICAS = 3

failed_nodes = set()

# Demonstration metrics (0-100).
# These are simulated inputs, not measured hardware metrics.
metrics = {
    "minikube": {"failure": 20, "cpu": 40, "memory": 50, "health": 0},
    "minikube-m02": {"failure": 60, "cpu": 80, "memory": 70, "health": 0},
    "minikube-m03": {"failure": 10, "cpu": 30, "memory": 40, "health": 0},
}


def ensure_namespace():
    try:
        v1.read_namespace(NAMESPACE)
    except ApiException as e:
        if e.status == 404:
            v1.create_namespace(
                client.V1Namespace(
                    metadata=client.V1ObjectMeta(name=NAMESPACE)
                )
            )
        else:
            raise


def get_nodes():
    result = []

    for node in v1.list_node().items:
        name = node.metadata.name

        ready = any(
            c.type == "Ready" and c.status == "True"
            for c in node.status.conditions or []
        )

        values = metrics.get(
            name,
            {"failure": 25, "cpu": 40, "memory": 40, "health": 0}
        )

        result.append({
            "name": name,
            **values,
            "ready": ready and name not in failed_nodes,
            "failure_domain": name
        })

    return analyse_nodes(result)


def get_pods():
    return v1.list_namespaced_pod(
        namespace=NAMESPACE,
        label_selector="app=risk-demo"
    ).items


def pod_info():
    result = []

    for pod in get_pods():
        result.append({
            "name": pod.metadata.name,
            "node": pod.spec.node_name,
            "status": pod.status.phase
        })

    return result


def create_replica(node_name, replica_number):
    name = f"replica-{replica_number}"

    pod = client.V1Pod(
        metadata=client.V1ObjectMeta(
            name=name,
            labels={"app": "risk-demo"}
        ),
        spec=client.V1PodSpec(
            node_name=node_name,
            containers=[
                client.V1Container(
                    name="nginx",
                    image="nginx:alpine",
                    ports=[client.V1ContainerPort(container_port=80)]
                )
            ]
        )
    )

    try:
        v1.create_namespaced_pod(NAMESPACE, pod)
        return name
    except ApiException as e:
        if e.status == 409:
            return name
        raise


def deploy_replicas():
    ensure_namespace()

    nodes = get_nodes()
    selected = select_nodes(nodes, REPLICAS)

    if not selected:
        raise HTTPException(
            status_code=503,
            detail="No eligible nodes available"
        )

    existing = get_pods()
    existing_names = {p.metadata.name for p in existing}

    # Keep existing healthy replicas
    active = [
        p for p in existing
        if p.metadata.name in existing_names
        and p.spec.node_name not in failed_nodes
        and p.status.phase != "Failed"
    ]

    missing = REPLICAS - len(active)

    if missing > 0:
        occupied = {p.spec.node_name for p in active}

        candidates = [
            n for n in selected
            if n["name"] not in occupied
        ]

        # If fewer healthy nodes remain than replicas,
        # allow multiple replicas on the safest available nodes.
        if not candidates:
            candidates = selected

        for i in range(missing):
            node = candidates[i % len(candidates)]
            replica_number = 1

            while f"replica-{replica_number}" in existing_names:
                replica_number += 1

            create_replica(node["name"], replica_number)
            existing_names.add(f"replica-{replica_number}")

    return {
        "message": "Placement operation completed",
        "selected_nodes": [n["name"] for n in selected],
        "replicas": pod_info()
    }


@app.get("/")
def home():
    return {
        "project": "Risk Aware Replica Placement",
        "status": "running",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/nodes")
def nodes():
    return get_nodes()


@app.get("/api/status")
def status():
    return {
        "nodes": get_nodes(),
        "replicas": pod_info(),
        "failed_nodes": list(failed_nodes)
    }


@app.post("/api/deploy")
def deploy():
    return deploy_replicas()


@app.post("/api/fail/{node_name}")
def simulate_failure(node_name: str):
    known = {n["name"] for n in get_nodes()}

    if node_name not in known:
        raise HTTPException(status_code=404, detail="Node not found")

    failed_nodes.add(node_name)

    # Remove pods assigned to the simulated failed node
    for pod in get_pods():
        if pod.spec.node_name == node_name:
            v1.delete_namespaced_pod(
                name=pod.metadata.name,
                namespace=NAMESPACE
            )

    recovery = deploy_replicas()

    return {
        "message": f"Simulated failure on {node_name}",
        "recovery": recovery
    }


@app.post("/api/recover/{node_name}")
def recover_node(node_name: str):
    if node_name not in {n["name"] for n in get_nodes()}:
        raise HTTPException(status_code=404, detail="Node not found")

    failed_nodes.discard(node_name)

    return deploy_replicas()

from dashboard import router as dashboard_router
app.include_router(dashboard_router)
