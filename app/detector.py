import time

from collections import defaultdict, deque
from statistics import mean, stdev

from notifier import alert_anomaly, alert_global
from blocker import block_ip, is_blocked, blocked_ips
from state import get_state, save_state
from unbanner import cleanup_expired
from database import save_alert
from geoip import get_ip_info


# =========================
# CONFIG
# =========================
WINDOW_SIZE = 10

MIN_BASELINE = 10
Z_THRESHOLD = 3.0
COOLDOWN = 300
BASELINE_INTERVAL = 5
MIN_REQUEST_THRESHOLD = 15


# =========================
# SAFE IPS (RESTORED - IMPORTANT FOR FP REDUCTION)
# =========================
SAFE_IPS = {
    "127.0.0.1",
    "::1",
    "localhost",
    "172.18.0.1"
}


# =========================
# DATA STRUCTURES
# =========================
ip_requests = defaultdict(deque)
global_requests = deque()

ip_history = defaultdict(lambda: deque(maxlen=50))
global_history = deque(maxlen=50)

ip_last_alert = {}
global_last_alert = 0
last_baseline_update = 0


# =========================
# HELPERS
# =========================
def normalize_ip(ip):
    return ip if ip else "internal"


def cleanup(queue, now):
    while queue and now - queue[0] > WINDOW_SIZE:
        queue.popleft()


def safe_stdev(values):
    if len(values) < 2:
        return 1
    return max(stdev(values), 1)


def get_severity(z):
    if z >= 6:
        return "CRITICAL"
    elif z >= 4:
        return "HIGH"
    return "MEDIUM"


# =========================
# MAIN HANDLER
# =========================
def handle_event(event):

    global global_last_alert, last_baseline_update

    cleanup_expired()
    state = get_state()
    now = time.time()

    ip = normalize_ip(event.get("ip"))

    # =========================
    # IGNORE SAFE IPS (FP REDUCTION FIX)
    # =========================
    if ip in SAFE_IPS:
        return

    # =========================
    # TRACK REQUESTS
    # =========================
    ip_requests[ip].append(now)
    cleanup(ip_requests[ip], now)
    ip_rate = len(ip_requests[ip])

    global_requests.append(now)
    cleanup(global_requests, now)
    global_rate = len(global_requests)

    # =========================
    # STATE INIT
    # =========================
    state.setdefault("alerts", [])
    state.setdefault("traffic_history", [])
    state.setdefault("blocked_ips", [])
    state.setdefault("status", "running")

    state["blocked_ips"] = list(blocked_ips.keys())

    state["traffic_history"].append({
        "time": time.strftime("%H:%M:%S"),
        "rate": global_rate
    })

    state["traffic_history"] = state["traffic_history"][-30:]

    # =========================
    # BASELINE UPDATE (IMPROVED)
    # =========================
    if now - last_baseline_update >= BASELINE_INTERVAL:
        global_history.append(global_rate)

        ip_history[ip].append(ip_rate)

        last_baseline_update = now

    # =========================
    # LEARNING PHASE
    # =========================
    if len(global_history) < MIN_BASELINE:
        print(f"[LEARNING] {len(global_history)}/{MIN_BASELINE}")
        save_state(state)
        return

    # =========================
    # GLOBAL DETECTION
    # =========================
    avg = mean(global_history)
    deviation = safe_stdev(global_history)
    z_score = (global_rate - avg) / deviation

    print(f"[DEBUG] GLOBAL rate={global_rate} avg={avg:.2f} z={z_score:.2f}")

    if z_score > Z_THRESHOLD and global_rate >= MIN_REQUEST_THRESHOLD:

        if now - global_last_alert > COOLDOWN:

            severity = get_severity(z_score)

            print(f">>> GLOBAL {severity} ALERT <<<")

            if severity in ["HIGH", "CRITICAL"]:
                alert_global(global_rate, avg, z_score)

            state["alerts"].append({
                "type": "global",
                "ip": "ALL TRAFFIC",
                "rate": global_rate,
                "z": round(z_score, 2),
                "severity": severity,
                "time": time.strftime("%H:%M:%S")
            })

            save_alert(
                "global",
                "ALL",
                global_rate,
                round(z_score, 2),
                severity,
                time.strftime("%H:%M:%S")
            )

            global_last_alert = now

    # =========================
    # IP DETECTION
    # =========================
    if len(ip_history[ip]) >= MIN_BASELINE:

        ip_avg = mean(ip_history[ip])
        ip_std = safe_stdev(ip_history[ip])
        ip_z = (ip_rate - ip_avg) / ip_std

        print(f"[DEBUG] IP={ip} rate={ip_rate} avg={ip_avg:.2f} z={ip_z:.2f}")

        if ip_z > Z_THRESHOLD and ip_rate >= MIN_REQUEST_THRESHOLD:

            last_alert = ip_last_alert.get(ip, 0)

            if now - last_alert > COOLDOWN:

                severity = get_severity(ip_z)

                print(f">>> {severity} IP ALERT: {ip} <<<")

                geo = get_ip_info(ip)

                country = geo.get("country", "Unknown")
                city = geo.get("city", "Unknown")
                asn = geo.get("asn", "Unknown ISP")

                print(f"[THREAT INTEL] IP={ip} {country}/{city}/{asn}")

                if severity in ["HIGH", "CRITICAL"]:
                    alert_anomaly(ip, ip_rate, ip_avg, ip_z)

                state["alerts"].append({
                    "type": "ip",
                    "ip": ip,
                    "country": country,
                    "city": city,
                    "asn": asn,
                    "rate": ip_rate,
                    "z": round(ip_z, 2),
                    "severity": severity,
                    "time": time.strftime("%H:%M:%S")
                })

                save_alert(
                    "ip",
                    ip,
                    ip_rate,
                    round(ip_z, 2),
                    severity,
                    time.strftime("%H:%M:%S")
                )

                if severity in ["HIGH", "CRITICAL"] and not is_blocked(ip):
                    block_ip(ip)

                ip_last_alert[ip] = now

    # =========================
    # SAVE STATE
    # =========================
    state["alerts"] = state["alerts"][-50:]
    save_state(state)
