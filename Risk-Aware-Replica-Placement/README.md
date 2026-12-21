cat > README.md <<'EOF'
# Risk-Aware Replica Placement for High Availability Applications

## 1. Project Overview

Risk-Aware Replica Placement is a cloud computing project that aims to improve application availability by intelligently distributing application replicas across Kubernetes nodes.

Traditional replica placement may distribute replicas without considering the failure risk of individual nodes. If multiple replicas are placed on high-risk nodes, a node failure can affect application availability.

Our proposed system evaluates node health, resource utilisation and failure history before deciding where replicas should be placed.

The objective is to minimise simultaneous replica failures and improve application reliability.

## 2. Objectives

- Implement risk-aware replica placement in Kubernetes.
- Monitor node health and resource utilisation.
- Calculate a risk score for each node.
- Distribute replicas across different failure domains.
- Detect simulated node failures.
- Recover replicas on healthier nodes.
- Provide a dashboard to visualise node status and replica distribution.
- Compare default placement with risk-aware placement.

## 3. System Architecture

The system consists of the following components:

1. **Client / Load Balancer:** Sends application requests to available replicas.
2. **Kubernetes Cluster:** Provides the infrastructure for running application replicas.
3. **Node Monitor:** Collects node health and resource information.
4. **Risk Analyser:** Calculates risk scores for individual nodes.
5. **Placement Engine:** Selects suitable nodes for replica placement.
6. **Replica Manager:** Manages application replica deployment.
7. **Recovery Manager:** Handles replica recovery after simulated node failures.
8. **Dashboard:** Displays node health, risk scores and replica distribution.
9. **Kubernetes API:** Communicates with the Kubernetes cluster.

## 4. Risk Calculation

The system calculates a weighted risk score for each node.

The risk formula is:

R = 0.35F + 0.25C + 0.20M + 0.20H

Where:

- F = Node failure history
- C = CPU utilisation
- M = Memory utilisation
- H = Node health indicator

All factors are normalised to a scale of 0–100.

A higher risk score indicates a less suitable node for replica placement.

The placement engine considers:
- Node risk score.
- Node availability and health.
- Available CPU and memory resources.
- Distribution across failure domains.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| FastAPI | Backend API |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| Docker | Containerisation |
| HTML, CSS, JavaScript | Dashboard |
| Kubernetes Python Client | Cluster interaction |
| Prometheus | Monitoring architecture |
| SQLite | Data storage |

## 6. Project Structure

```text
risk-aware-replica-placement/
│
├── application/
│
├── backend/
│   ├── main.py
│   ├── placement.py
│   ├── risk_engine.py
│   └── dashboard.py
│
├── dashboard/
│
├── kubernetes/
│
├── .gitignore
└── README.md
