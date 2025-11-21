"""
Safe Recon Scanner (Simulation Only)
Scans a simulated hosts.json file instead of real network traffic.
"""

import json
import time

def load_simulated_hosts():
    return [
        {"ip": "172.20.0.2", "ports": [22, 80, 443]},
        {"ip": "172.20.0.3", "ports": [21, 8080]},
        {"ip": "172.20.0.4", "ports": []},  # offline host
    ]

def banner_for_port(port):
    banners = {
        22: "OpenSSH 7.9p1 Debian",
        80: "Apache HTTPD 2.4.29",
        443: "Nginx Reverse Proxy",
        21: "Pure-FTPd",
        8080: "Tomcat Development Server"
    }
    return banners.get(port, "Unknown Service")

def recon_scan():
    hosts = load_simulated_hosts()
    results = []

    print("[+] Starting simulated reconnaissance scan...\n")
    time.sleep(1)

    for host in hosts:
        host_result = {
            "ip": host["ip"],
            "open_ports": []
        }

        print(f"[+] Checking {host['ip']} ...")

        for p in host["ports"]:
            banner = banner_for_port(p)
            host_result["open_ports"].append({"port": p, "banner": banner})
            print(f"    - Port {p} open ({banner})")

        results.append(host_result)

    with open("recon_report.json", "w") as f:
        json.dump(results, f, indent=2)

    print("\n[+] Recon completed. Results saved to recon_report.json")

if __name__ == "__main__":
    recon_scan()
