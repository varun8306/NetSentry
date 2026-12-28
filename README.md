🛡️ NetSentry
Network Discovery & Device Inventory Dashboard

<p align="center">
A lightweight network discovery and device inventory platform built with Python and Flask.
</p>

<p align="center">
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)
![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Linux-green)
![Version](https://img.shields.io/badge/Version-0.3.0-orange)
</p>

📌 Overview

NetSentry is a lightweight network discovery and device inventory application designed to provide visibility into devices observable on a local network.

Built using Python, Flask, and SQLite, NetSentry provides a web-based dashboard for viewing network information, discovering visible devices through passive neighbor-table inspection, and maintaining device inventory records.

The project is designed to run on Android through Termux as well as Linux environments.

✨ Key Features
Feature	Description
🌐 Network Information	Displays available network interface information
📡 Network Discovery	Passive discovery using OS neighbor tables
💻 Device Inventory	Maintains records of discovered devices
🗄️ SQLite Database	Stores device information locally
📊 Dashboard	Web-based interface for network visibility
🔌 REST API	Provides endpoints for network and device information
📱 Termux Support	Runs on Android using Termux
🧪 Testing	Includes API tests
🛠️ Technology Stack
Backend: Python, Flask
Frontend: HTML, CSS, JavaScript
Database: SQLite
Network Information: Linux networking interfaces and neighbor tables
Environment: Android Termux and Linux
📂 Project Structure
text
NetSentry/
│
├── app.py                  # Flask application
├── database.py             # Database management
├── discovery.py            # Network discovery logic
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── LICENSE                 # License
│
├── static/
│   ├── css/
│   │   └── style.css       # Dashboard styling
│   └── js/
│       └── dashboard.js   # Dashboard functionality
│
├── templates/
│   └── index.html          # Main dashboard
│
└── tests/
    └── test_api.py         # API tests

📲 Installation
Android (Termux)

Step 1 — Update packages

bash
pkg update && pkg upgrade -y


Step 2 — Install required packages

bash
pkg install python git iproute2 -y


Step 3 — Clone the repository

bash
git clone https://github.com/varun8306/NetSentry.git


Step 4 — Enter the project directory

bash
cd NetSentry


Step 5 — Install Python dependencies

bash
pip install -r requirements.txt


Step 6 — Launch NetSentry

bash
python app.py

🌍 Access Dashboard

Open Chrome or another browser on the same phone:

text
http://127.0.0.1:5000

🔌 API Documentation
Method	Endpoint	Function
GET	/api/network/interfaces	Retrieve network interfaces
GET	/api/network/local	Retrieve local IP and network information
POST	/api/network/discover	Import visible neighbor-table entries
GET	/api/network/status	Retrieve discovery status
GET	/api/devices	List inventoried devices
GET	/api/devices/<id>	Retrieve device details
GET	/api/summary	Retrieve dashboard statistics
🧪 Running Tests

Install project dependencies:

bash
pip install -r requirements.txt


Execute tests:

bash
python -m pytest -q

🔐 Security & Privacy

NetSentry Phase 2 uses passive network discovery.

Reads entries already available in the operating system's neighbor table.
Does not actively ping, port-scan, or probe subnet hosts.
Stores inventory information in a local SQLite database.
Network visibility depends on operating system and network restrictions.
Missing neighbor entries do not necessarily indicate that a device is offline.

Important: Use this application only on networks you own or have explicit authorization to monitor.

Keep the Flask development server bound to localhost during testing.

🚀 Roadmap

Potential future improvements:

Enhanced device identification
Historical device activity
Device inventory export
Improved dashboard analytics
Additional network information
Expanded automated testing
🤝 Contributions

Suggestions, bug reports, and improvements are welcome.

You can contribute by opening an issue or submitting a pull request.

👨‍💻 Developer

Varun8306

GitHub: @varun8306

Project Repository: NetSentry

📄 License

This project is distributed under the license included in the repository. See LICENSE for details.

<p align="center">
**NetSentry**
<br/>
*Understand Your Network. Monitor Your Devices.*
</p>
