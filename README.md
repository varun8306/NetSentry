🛡️ NetSentry
Network Discovery & Device Intelligence Dashboard

Version: 0.3.0
Platform: Python | Flask | SQLite | Android Termux

NetSentry is a lightweight network discovery and device inventory application designed to help users understand and monitor devices visible on their local network.

It provides a web-based dashboard, network information, device inventory, and discovery status through a simple Flask application.

✨ Features
Network interface information
Local IP address detection
Subnet and default gateway detection where available
Passive network neighbor discovery
Device inventory management
SQLite database storage
First-seen and last-seen device tracking
Flask REST API
Web-based dashboard
Android Termux support
📱 Platform Support
Android (Termux)
Linux
Python 3
📂 Project Structure
text
NetSentry/
├── app.py
├── database.py
├── discovery.py
├── requirements.txt
├── README.md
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

⚙️ Installation on Android (Termux)
1. Update packages
bash
pkg update && pkg upgrade -y

2. Install dependencies
bash
pkg install python iproute2 git -y

3. Clone the repository
bash
git clone https://github.com/varun8306/NetSentry.git

4. Enter the project
bash
cd NetSentry

5. Install Python requirements
bash
pip install -r requirements.txt

6. Start NetSentry
bash
python app.py


Open the following address in your phone browser:

http://127.0.0.1:5000

🔌 API Endpoints
Method	Endpoint	Description
GET	/api/network/interfaces	Network interfaces
GET	/api/network/local	Local network information
POST	/api/network/discover	Passive device discovery
GET	/api/network/status	Discovery status
GET	/api/devices	Device inventory
GET	/api/devices/<id>	Device details
GET	/api/summary	Dashboard statistics
🧪 Testing

Install the dependencies:

bash
pip install -r requirements.txt


Run tests:

bash
python -m pytest -q

🔐 Security & Privacy

NetSentry Phase 2 uses passive discovery based on entries already available in the operating system's neighbor table.

It does not perform unauthorized network access.
It does not actively scan or probe subnet hosts.
Device visibility depends on Android and network permissions.
MAC addresses may be unavailable or randomized.
Missing neighbor entries do not necessarily mean a device is offline.

Use NetSentry only on networks you own or have explicit authorization to monitor.

The Flask development server should remain bound to localhost during testing.

🚀 Future Development

Potential improvements include:

Enhanced device inventory
Device identification
Historical network activity
Improved dashboard analytics
Exportable device reports
Additional platform support
👨‍💻 Developer

GitHub: https://github.com/varun8306

Project: NetSentry

📄 License

See the LICENSE file.

NetSentry — Understand Your Network.

