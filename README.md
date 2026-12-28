# NetSentry — Phase 2 starter

Version 0.2.0 — Network discovery and device inventory foundation.

## Implemented
- Network interface metadata (best effort on Android/Termux)
- Local IPv4, subnet and default gateway detection where exposed by `ip`
- Passive neighbor-table discovery (`ip neigh`, with `/proc/net/arp` fallback)
- SQLite inventory with first-seen, last-seen and observed status
- Flask APIs for network details, discovery status and device details
- Phase 1 database migration that preserves existing devices

## Android Termux setup

```sh
pkg update
pkg install python iproute2
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in Chrome on the same phone.

If Android/Termux cannot expose an interface or gateway, the API returns `null` or
`limited`; this is an OS permission/platform limitation, not proof that no network exists.

## APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/network/interfaces` | Visible interfaces |
| GET | `/api/network/local` | Local IP, subnet and gateway |
| POST | `/api/network/discover` | Import current neighbor-table entries |
| GET | `/api/network/status` | Discovery mode and latest inventory time |
| GET | `/api/devices` | Device inventory |
| GET | `/api/devices/<id>` | Device details |
| GET | `/api/summary` | Dashboard counters |

## Discovery safety and limitations

Phase 2 begins with passive discovery only. `POST /api/network/discover` reads
entries already present in the phone's OS neighbor table; it does not ping,
port-scan, or probe subnet hosts. Android Wi-Fi client isolation, VPNs, mobile
data routing and permission restrictions can hide devices. A missing entry is
not marked offline. MAC addresses may be randomized or unavailable.

The Flask development server binds to `127.0.0.1`. Keep it local while testing.
Use only networks you own or are explicitly authorized to monitor.

## Run tests

```sh
python -m pip install -r requirements.txt
python -m pytest -q
```
