# 🛡️ NetSentry

### Network Discovery & Device Inventory Platform

NetSentry is a lightweight network monitoring and device inventory application built with Python and Flask.

It provides a local dashboard and REST APIs for viewing network information, discovering devices from the operating system's existing neighbor table, and maintaining a SQLite-based device inventory.

**Version:** 0.3.0  
**Status:** Development  
**Platform:** Python / Android Termux / Linux

---

## ✨ Features

- **Network Information:** View available network interfaces, local IPv4 address, subnet and default gateway where exposed by the operating system.
- **Passive Device Discovery:** Read existing neighbor-table entries without actively probing network devices.
- **Device Inventory:** Maintain device records using SQLite.
- **Device Tracking:** Record first-seen, last-seen and observed status.
- **REST API:** Access network information and device inventory through Flask endpoints.
- **Web Dashboard:** View network and device information through a browser.
- **Android Termux Support:** Run the application locally on compatible Android devices.

---

## 🧰 Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Flask |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Environment | Termux / Linux |
| Network Information | iproute2 |

---

## 📁 Project Structure

```text
NetSentry/
├── app.py
├── database.py
├── discovery.py
├── requirements.txt
├── README.md
├── LICENSE
├── netsentry.db
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── dashboard.js
├── templates/
│   └── index.html
└── tests/
    └── test_api.py
