WEIGHTS = {
    "failure": 0.35,
    "cpu": 0.25,
    "memory": 0.20,
    "health": 0.20
}

def calculate_risk(node):
    risk = (
        node["failure"] * WEIGHTS["failure"] +
        node["cpu"] * WEIGHTS["cpu"] +
        node["memory"] * WEIGHTS["memory"] +
        node["health"] * WEIGHTS["health"]
    )

    return round(risk, 2)


def analyse_nodes(nodes):
    results = []

    for node in nodes:
        score = calculate_risk(node)

        results.append({
            **node,
            "risk_score": score,
            "risk_level": (
                "HIGH" if score >= 60 else
                "MEDIUM" if score >= 35 else
                "LOW"
            )
        })

    return sorted(results, key=lambda x: x["risk_score"])
