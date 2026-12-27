# NetSentry

**Network Visibility. Threat Detection. Smarter Security.**

NetSentry is an educational network-monitoring and security-analysis platform built with Python, Flask, SQLite, HTML, CSS and JavaScript.

## Current status

Version 0.1.0 — Phase 1 starter.

- Flask web application
- SQLite database initialization
- Health, summary, devices and alerts API endpoints
- Initial responsive dashboard
- Safe starter data is not generated automatically

## Features planned

1. Dashboard and system health
2. Authorized network device inventory
3. Passive traffic statistics
4. Rule-based suspicious activity alerts
5. Alert management and reporting
6. Automated tests and documentation

## Safety

Use NetSentry only on networks and devices you own or have explicit permission to monitor. Packet capture may expose sensitive information. This project is designed to collect metadata for monitoring, not message contents or credentials. Do not capture traffic on public, workplace or third-party networks without written authorization.

## Requirements

- Windows 10/11, macOS or Linux
- Python 3.10+
- Git

## Run locally (Windows PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | API status |
| GET | `/api/summary` | Dashboard counters |
| GET | `/api/devices` | Device inventory |
| GET | `/api/alerts` | Latest alerts |

## Project structure

```text
NetSentry/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── css/style.css
    └── js/dashboard.js
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
