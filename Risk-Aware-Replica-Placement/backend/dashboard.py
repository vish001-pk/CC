from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Risk / Replica</title>

<style>
:root {
    --bg: #141711;
    --panel: #1e231b;
    --panel2: #252b20;
    --border: #343c2d;
    --olive: #a0ad70;
    --olive2: #c0ca98;
    --text: #e8eadf;
    --muted: #969e88;
    --yellow: #c3a35e;
    --red: #c87568;
}

* { box-sizing: border-box; }

body {
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: Inter, "Segoe UI", Arial, sans-serif;
}

.container {
    max-width: 1250px;
    margin: auto;
    padding: 38px 28px;
}

header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--border);
    padding-bottom: 24px;
    margin-bottom: 30px;
}

.brand {
    font-size: 22px;
    font-weight: 750;
    letter-spacing: 2px;
}

.brand span { color: var(--olive); }

.subtitle {
    color: var(--muted);
    font-size: 12px;
    letter-spacing: 1.5px;
    margin-top: 8px;
}

.online {
    color: var(--olive2);
    background: #303a27;
    border: 1px solid #52613d;
    padding: 8px 13px;
    border-radius: 30px;
    font-size: 11px;
    letter-spacing: 1px;
}

.section-title {
    font-size: 13px;
    letter-spacing: 1.6px;
    color: var(--muted);
    margin: 30px 0 15px;
}

.overview {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
}

.card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 21px;
}

.metric-label {
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 1.3px;
}

.metric-value {
    font-size: 32px;
    font-weight: 700;
    margin-top: 13px;
    color: var(--olive2);
}

.metric-note {
    font-size: 12px;
    color: var(--muted);
    margin-top: 7px;
}

.actions {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 20px;
}

button {
    border: 1px solid #596847;
    background: #35412b;
    color: #e8eadf;
    padding: 11px 16px;
    border-radius: 7px;
    cursor: pointer;
    font-size: 12px;
    font-weight: 650;
    transition: .2s;
}

button:hover {
    background: #485638;
    border-color: var(--olive);
}

button.danger {
    background: #3b2925;
    border-color: #75483d;
    color: #e4aaa0;
}

button.danger:hover { background: #57352d; }

button.recover {
    background: #303d29;
    color: var(--olive2);
}

.nodes {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
}

.node-name {
    font-size: 16px;
    font-weight: 650;
    margin-bottom: 18px;
}

.risk-score {
    font-size: 36px;
    font-weight: 750;
    margin-bottom: 5px;
}

.low { color: var(--olive2); }
.medium { color: var(--yellow); }
.high { color: var(--red); }

.risk-label {
    font-size: 10px;
    letter-spacing: 1.3px;
}

.progress {
    height: 5px;
    background: #3a4232;
    border-radius: 10px;
    margin: 15px 0;
    overflow: hidden;
}

.progress-inner {
    height: 100%;
    border-radius: 10px;
    background: var(--olive);
}

.node-details {
    font-size: 12px;
    line-height: 2;
    color: var(--muted);
}

.node-status {
    font-size: 11px;
    margin-top: 12px;
    color: var(--olive2);
}

.table-wrap { overflow-x: auto; }

table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
}

th {
    color: var(--muted);
    font-size: 10px;
    letter-spacing: 1px;
    font-weight: 600;
}

th, td {
    text-align: left;
    padding: 15px 12px;
    border-bottom: 1px solid var(--border);
}

td { color: var(--text); }

.running { color: var(--olive2); }
.pending { color: var(--yellow); }
.failed { color: var(--red); }

#message {
    color: var(--olive2);
    font-size: 12px;
    margin-top: 14px;
    min-height: 18px;
}

.footer {
    color: #68705f;
    font-size: 10px;
    letter-spacing: 1px;
    margin-top: 35px;
    border-top: 1px solid var(--border);
    padding-top: 18px;
}

@media(max-width: 750px) {
    .overview, .nodes { grid-template-columns: 1fr; }
    .container { padding: 22px 15px; }
    header { align-items: flex-start; gap: 15px; }
}
</style>
</head>

<body>
<div class="container">

<header>
    <div>
        <div class="brand">RISK <span>/</span> REPLICA</div>
        <div class="subtitle">KUBERNETES · HIGH AVAILABILITY MONITOR</div>
    </div>
    <div class="online">● SYSTEM ONLINE</div>
</header>

<div class="section-title">CLUSTER OVERVIEW</div>

<div class="overview">
    <div class="card">
        <div class="metric-label">AVAILABLE NODES</div>
        <div class="metric-value" id="nodeCount">--</div>
        <div class="metric-note">Healthy cluster nodes</div>
    </div>
    <div class="card">
        <div class="metric-label">RUNNING REPLICAS</div>
        <div class="metric-value" id="replicaCount">--</div>
        <div class="metric-note">Active application instances</div>
    </div>
    <div class="card">
        <div class="metric-label">FAILED NODES</div>
        <div class="metric-value" id="failedCount">--</div>
        <div class="metric-note">Simulated failure events</div>
    </div>
</div>

<div class="actions">
    <button onclick="deploy()">+ Deploy Replicas</button>
    <button onclick="refresh()">↻ Refresh Data</button>
</div>

<div id="message"></div>

<div class="section-title">NODE RISK ANALYSIS</div>
<div class="nodes" id="nodes"></div>

<div class="section-title">REPLICA PLACEMENT</div>
<div class="card table-wrap">
    <table>
        <thead>
            <tr>
                <th>REPLICA</th>
                <th>ASSIGNED NODE</th>
                <th>STATUS</th>
            </tr>
        </thead>
        <tbody id="replicas"></tbody>
    </table>
</div>

<div class="footer">
    RISK-AWARE REPLICA PLACEMENT · CLOUD COMPUTING PROJECT
</div>

</div>

<script>
async function api(path, method = "GET") {
    const response = await fetch(path, {method});
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Request failed");
    return data;
}

function message(text) {
    document.getElementById("message").textContent = text;
}

async function refresh() {
    try {
        const data = await api("/api/status");

        const available = data.nodes.filter(n => n.ready).length;
        const running = data.replicas.filter(p => p.status === "Running").length;

        document.getElementById("nodeCount").textContent =
            available + " / " + data.nodes.length;
        document.getElementById("replicaCount").textContent = running;
        document.getElementById("failedCount").textContent =
            data.failed_nodes.length;

        document.getElementById("nodes").innerHTML =
            data.nodes.map(n => {
                const failed = data.failed_nodes.includes(n.name);
                const level = n.risk_level.toLowerCase();
                const colour = level === "low" ? "low" :
                    level === "medium" ? "medium" : "high";

                return `
                <div class="card">
                    <div class="node-name">${n.name}</div>
                    <div class="risk-score ${colour}">${n.risk_score}</div>
                    <div class="risk-label ${colour}">${n.risk_level} RISK</div>
                    <div class="progress">
                        <div class="progress-inner"
                             style="width:${Math.min(n.risk_score,100)}%"></div>
                    </div>
                    <div class="node-details">
                        CPU LOAD &nbsp;&nbsp; ${n.cpu}%<br>
                        MEMORY &nbsp;&nbsp;&nbsp; ${n.memory}%<br>
                        FAILURE RISK &nbsp; ${n.failure}%
                    </div>
                    <div class="node-status">
                        ${failed ? "● SIMULATED FAILURE" :
                          n.ready ? "● NODE READY" : "● NODE NOT READY"}
                    </div>
                    ${failed
                      ? `<button class="recover" onclick="recoverNode('${n.name}')">Recover Node</button>`
                      : `<button class="danger" onclick="failNode('${n.name}')">Simulate Failure</button>`
                    }
                </div>`;
            }).join("");

        document.getElementById("replicas").innerHTML =
            data.replicas.length
            ? data.replicas.map(p => {
                const status = p.status.toLowerCase();
                return `<tr>
                    <td>${p.name}</td>
                    <td>${p.node || "Unassigned"}</td>
                    <td class="${status}">● ${p.status}</td>
                </tr>`;
            }).join("")
            : `<tr><td colspan="3">No replicas deployed</td></tr>`;

    } catch (error) {
        message("ERROR: " + error.message);
    }
}

async function deploy() {
    try {
        message("Deploying replicas...");
        await api("/api/deploy", "POST");
        message("Placement operation completed.");
        await refresh();
    } catch (error) { message(error.message); }
}

async function failNode(name) {
    if (!confirm("Simulate failure of " + name + "?")) return;
    try {
        message("Simulating node failure...");
        await api("/api/fail/" + encodeURIComponent(name), "POST");
        message("Failure simulated. Replacement placement triggered.");
        await refresh();
    } catch (error) { message(error.message); }
}

async function recoverNode(name) {
    try {
        message("Recovering node...");
        await api("/api/recover/" + encodeURIComponent(name), "POST");
        message("Node recovered and made eligible for placement.");
        await refresh();
    } catch (error) { message(error.message); }
}

refresh();
setInterval(refresh, 5000);
</script>
</body>
</html>
"""

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    return PAGE
