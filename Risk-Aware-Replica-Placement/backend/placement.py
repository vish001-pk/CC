def select_nodes(nodes, replica_count=3):
    eligible = [
        node for node in nodes
        if node["ready"]
        and node["cpu"] < 90
        and node["memory"] < 90
        and node["health"] < 50
    ]

    eligible.sort(key=lambda n: n["risk_score"])

    selected = []
    used_domains = set()

    for node in eligible:
        domain = node["failure_domain"]

        if domain not in used_domains:
            selected.append(node)
            used_domains.add(domain)

        if len(selected) == replica_count:
            break

    return selected
