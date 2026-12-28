import ipaddress
import platform
import re
import shutil
import socket
import subprocess
from pathlib import Path
from datetime import datetime, timezone


def run_command(args, timeout=4):
    try:
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False
        )
        return result.stdout if result.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def get_ip_tool():
    return shutil.which("ip")


def get_type(name):
    if name.startswith(("wlan", "wifi")):
        return "Wi-Fi"
    if name.startswith(("rmnet", "ccmni", "pdp")):
        return "Cellular"
    if name == "lo":
        return "Loopback"
    return "Ethernet/Other"


def get_interfaces():
    ip_tool = get_ip_tool()

    links = {}
    addresses = {}

    if ip_tool:
        # Read interface information using iproute2.
        # This avoids requiring access to /sys/class/net.
        link_output = run_command([ip_tool, "-o", "link", "show"])

        for line in link_output.splitlines():
            match = re.match(
                r"\d+:\s+([^:@]+)(?:@[^:]+)?:\s+<([^>]*)>.*",
                line
            )
            if not match:
                continue

            name = match.group(1)
            flags = match.group(2).split(",")

            mac_match = re.search(r"\blink/ether\s+([0-9a-fA-F:]+)", line)

            links[name] = {
                "status": "active" if "UP" in flags else "down",
                "mac_address": mac_match.group(1).lower()
                if mac_match else None
            }

        address_output = run_command(
            [ip_tool, "-o", "-4", "addr", "show"]
        )

        for line in address_output.splitlines():
            match = re.match(
                r"\d+:\s+([^ ]+)\s+.*?\binet\s+([0-9.]+)/(\d+)",
                line
            )

            if match:
                name = match.group(1).split("@")[0]
                addresses[name] = {
                    "ipv4": match.group(2),
                    "prefix": int(match.group(3))
                }

    # Optional sysfs fallback. Android may deny access.
    sys_net = Path("/sys/class/net")

    try:
        if sys_net.is_dir():
            for interface in sys_net.iterdir():
                name = interface.name

                if name not in links:
                    links[name] = {
                        "status": "unknown",
                        "mac_address": None
                    }

                try:
                    state = (interface / "operstate").read_text().strip()
                    links[name]["status"] = (
                        "active" if state == "up" else state
                    )
                except (OSError, PermissionError):
                    pass

                try:
                    mac = (interface / "address").read_text().strip()
                    if mac and mac != "00:00:00:00:00:00":
                        links[name]["mac_address"] = mac.lower()
                except (OSError, PermissionError):
                    pass

    except (OSError, PermissionError):
        # Expected on some Android/Termux installations.
        pass

    names = set(links) | set(addresses)

    results = []

    for name in sorted(names):
        link = links.get(name, {})
        addr = addresses.get(name, {})

        results.append({
            "name": name,
            "status": link.get("status", "unknown"),
            "ipv4": addr.get("ipv4"),
            "prefix": addr.get("prefix"),
            "mac_address": link.get("mac_address"),
            "type": get_type(name)
        })

    # Fallback when interface enumeration is restricted.
    if not results:
        local_ip = get_local_ip()

        if local_ip:
            results.append({
                "name": "system-default",
                "status": "active",
                "ipv4": local_ip,
                "prefix": None,
                "mac_address": None,
                "type": "Unknown"
            })

    return results


def get_local_ip():
    # UDP connect determines the selected local address.
    # It does not send an application data packet.
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(2)
        sock.connect(("192.0.2.1", 80))
        address = sock.getsockname()[0]
        sock.close()

        if not address.startswith("127."):
            return address

    except OSError:
        pass

    return None


def get_network_details():
    interfaces = get_interfaces()

    selected = next(
        (
            item for item in interfaces
            if item.get("ipv4")
            and not item["ipv4"].startswith("127.")
        ),
        None
    )

    local_ip = selected.get("ipv4") if selected else get_local_ip()

    gateway = None
    ip_tool = get_ip_tool()

    if ip_tool:
        route = run_command([ip_tool, "route", "show", "default"])
        match = re.search(r"\bvia\s+([0-9.]+)", route)

        if match:
            gateway = match.group(1)

    network = None
    mask = None
    available = None

    if selected and selected.get("prefix") is not None:
        try:
            interface = ipaddress.ip_interface(
                f"{local_ip}/{selected['prefix']}"
            )

            network = str(interface.network)
            mask = str(interface.network.netmask)

            if interface.network.prefixlen >= 31:
                available = interface.network.num_addresses
            else:
                available = max(
                    interface.network.num_addresses - 2, 0
                )

        except (ValueError, TypeError):
            pass

    return {
        "local_ip": local_ip,
        "connection": selected.get("type") if selected else "Unknown",
        "interface": selected.get("name") if selected else None,
        "gateway": gateway,
        "subnet": network,
        "subnet_mask": mask,
        "prefix_length": selected.get("prefix") if selected else None,
        "available_ipv4_addresses": available,
        "detection": "successful" if local_ip else "limited",
        "platform": platform.system()
    }


def get_neighbors():
    entries = []
    ip_tool = get_ip_tool()

    if ip_tool:
        output = run_command([ip_tool, "neigh", "show"])

        for line in output.splitlines():
            parts = line.split()

            if not parts:
                continue

            try:
                ipaddress.ip_address(parts[0])
            except ValueError:
                continue

            mac = None
            state = "unknown"

            if "lladdr" in parts:
                idx = parts.index("lladdr")

                if idx + 1 < len(parts):
                    mac = parts[idx + 1].lower()

            states = {
                "REACHABLE", "STALE", "DELAY", "PROBE",
                "FAILED", "INCOMPLETE", "PERMANENT", "NOARP"
            }

            for part in parts:
                if part.upper() in states:
                    state = part.lower()

            if mac and mac != "00:00:00:00:00:00":
                entries.append({
                    "ip_address": parts[0],
                    "mac_address": mac,
                    "hostname": None,
                    "neighbor_state": state
                })

    # ARP cache fallback.
    if not entries:
        arp_file = Path("/proc/net/arp")

        try:
            if arp_file.is_file():
                lines = arp_file.read_text(errors="ignore").splitlines()

                for line in lines[1:]:
                    parts = line.split()

                    if len(parts) >= 6:
                        mac = parts[3].lower()

                        if mac != "00:00:00:00:00:00":
                            entries.append({
                                "ip_address": parts[0],
                                "mac_address": mac,
                                "hostname": None,
                                "neighbor_state": "arp-cache"
                            })

        except (OSError, PermissionError):
            pass

    return entries


def discovery_snapshot():
    return {
        "network": get_network_details(),
        "interfaces": get_interfaces(),
        "devices": get_neighbors(),
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "method": "passive_neighbor_table"
    }
