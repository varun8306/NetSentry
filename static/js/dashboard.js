async function getJSON(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Request failed: ${response.status}`);
  return response.json();
}

async function refreshDashboard() {
  try {
    const [health, summary, devices, alerts] = await Promise.all([
      getJSON("/api/health"), getJSON("/api/summary"),
      getJSON("/api/devices"), getJSON("/api/alerts")
    ]);
    document.getElementById("api-status").textContent = health.status === "ok" ? "Online" : "Offline";
    document.getElementById("device-count").textContent = summary.devices;
    document.getElementById("alert-count").textContent = summary.open_alerts;
    document.getElementById("event-count").textContent = summary.traffic_events;
    document.getElementById("engine-status").textContent = summary.monitoring;

    const deviceBody = document.getElementById("device-table");
    deviceBody.innerHTML = "";
    if (!devices.length) {
      deviceBody.innerHTML = '<tr><td colspan="4" class="empty">No devices recorded yet.</td></tr>';
    } else {
      devices.forEach(device => {
        const tr = document.createElement("tr");
        [device.ip_address, device.mac_address || "—", device.hostname || "—", device.device_type || "Unknown"]
          .forEach(value => { const td = document.createElement("td"); td.textContent = value; tr.appendChild(td); });
        deviceBody.appendChild(tr);
      });
    }

    const alertList = document.getElementById("alert-list");
    alertList.innerHTML = "";
    if (!alerts.length) alertList.innerHTML = '<p class="empty">No alerts recorded yet.</p>';
    alerts.forEach(alert => {
      const item = document.createElement("div");
      item.className = "alert-item";
      const title = document.createElement("strong");
      title.textContent = alert.title;
      const desc = document.createElement("p");
      desc.textContent = alert.description || "No additional details.";
      const severity = document.createElement("span");
      severity.className = "severity";
      severity.textContent = alert.severity;
      item.append(severity, title, desc);
      alertList.appendChild(item);
    });
  } catch (error) {
    document.getElementById("api-status").textContent = "Unavailable";
    console.error("NetSentry dashboard refresh failed:", error);
  }
}
refreshDashboard();
setInterval(refreshDashboard, 15000);
