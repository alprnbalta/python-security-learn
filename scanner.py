# scanner.py - my first security script
# Author: alprnbalta

def scan_target(ip, ports):
    """Simulate scanning a list of ports on a target IP address."""
    print(f"\n[*] Scanning {ip}")
    print(f"[*] Checking {len(ports)} ports...\n")
    results = {}

    for port in ports:
        # In a real scanner, you'd try to connect here
        # For now, we'll simulate with a hardcoded open list
        open_ports = [22, 80, 443] # Simulated open ports
        if port in open_ports:
            result = f"[OPEN] Port {port}"
        else:
            result = f"[CLOSED] Port {port}"
        results.append(result)
        print(result)

    return results

# Entry point
target_ip = "192.168.1.1"
ports_to_scan = [21, 22, 23, 80, 443, 3306]

scan_target(target_ip, ports_to_scan)
