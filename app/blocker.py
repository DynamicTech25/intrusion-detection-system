import subprocess
import time
import json
import os

BLOCK_DURATION = 300  # seconds (5 mins)
BLOCK_FILE = "blocked.json"

# =========================
# LOAD / SAVE BLOCKED IPS
# =========================
def load_blocked():
    if not os.path.exists(BLOCK_FILE):
        return {}
    with open(BLOCK_FILE, "r") as f:
        return json.load(f)


def save_blocked(data):
    with open(BLOCK_FILE, "w") as f:
        json.dump(data, f)


blocked_ips = load_blocked()


# =========================
# BLOCK IP
# =========================
def block_ip(ip):
    if ip in blocked_ips:
        return

    print(f"[BLOCK] Blocking IP: {ip}")

    subprocess.run([
        "sudo", "iptables", "-I", "DOCKER-USER",
        "-s", ip, "-j", "DROP"
    ])

    blocked_ips[ip] = time.time()
    save_blocked(blocked_ips)


# =========================
# CHECK IF BLOCKED
# =========================
def is_blocked(ip):
    return ip in blocked_ips


# =========================
# UNBLOCK IP
# =========================
def unblock_ip(ip):
    if ip not in blocked_ips:
        return

    print(f"[UNBLOCK] Removing IP: {ip}")

    subprocess.run([
        "sudo", "iptables", "-D", "DOCKER-USER",
        "-s", ip, "-j", "DROP"
    ])

    del blocked_ips[ip]
    save_blocked(blocked_ips)
