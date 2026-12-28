async function getJSON(url, options) {
  const response = await fetch(url, options);
  if (!response.ok) throw new Error(`Request failed: ${response.status}`);
  return response.json();
}
const text = (id, value) => { document.getElementById(id).textContent = value ?? "—"; };

async function refreshDashboard() {
  try {
    const [health, summary, devices, alerts, network] = await Promise.all([
      getJSON("/api/health"), getJSON("/api/summary"), getJSON("/api/devices"),
      getJSON("/api/alerts"), getJSON("/api/network/local")
    ]);
    text("api-status", health.status === "ok" ? "Online" : "Offline");
    text("device-count", summary.devices);
    text("active-count", summary.active_devices);
    text("alert-count", summary.open_alerts);
    text("engine-status", "Passive");
    text("local-ip", network.local_ip);
    text("interface-name", network.interface);
    text("gateway", network.gateway);
    text("subnet", network.subnet);
    text("network-note", network.detection === "successful"
      ? `Connection: ${network.connection || "Unknown"} · Subnet mask: ${network.subnet_mask || "Unavailable"}`
      : "Android or the current connection may restrict access to network details.");

    const body = document.getElementById("device-table");
    body.replaceChildren();
    if (!devices.length) {
      const row = body.insertRow(); const cell = row.insertCell();
      cell.colSpan = 5; cell.className = "empty"; cell.textContent = "No devices recorded yet. Run discovery.";
    } else devices.forEach(device => {
      const row = body.insertRow();
      [device.ip_address, device.mac_address || "—", device.hostname || "—",
       device.status || "observed", device.last_seen || "—"].forEach(value => {
        row.insertCell().textContent = value;
      });
    });
    const alertList = document.getElementById("alert-list");
    alertList.textContent = alerts.length ? alerts.map(a => `${a.severity}: ${a.title}`).join(" · ") : "No alerts recorded yet.";
  } catch (error) {
    text("api-status", "Unavailable");
    console.error("NetSentry refresh failed:", error);
  }
}
document.getElementById("discover-button").addEventListener("click", async () => {
  const button = document.getElementById("discover-button");
  button.disabled = true; button.textContent = "Discovering…";
  try {
    const result = await getJSON("/api/network/discover", {method: "POST"});
    text("network-note", `${result.message} Devices observed: ${result.devices_observed}.`);
    await refreshDashboard();
  } catch (error) {
    text("network-note", `Discovery failed: ${error.message}`);
  } finally {
    button.disabled = false; button.textContent = "↻ Discover devices";
  }
});
refreshDashboard();
setInterval(refreshDashboard, 15000);
