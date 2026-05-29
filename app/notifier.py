import os
import json
import requests
from dotenv import load_dotenv

# =========================================
# LOAD ENV VARIABLES
# =========================================
load_dotenv()

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")


# =========================================
# SAFE EMAIL IMPORT (prevents crash)
# =========================================
try:
    from email_notifier import send_email_alert
except ImportError:
    send_email_alert = None


# =========================================
# SEND SLACK MESSAGE
# =========================================
def send_slack(message):

    if not SLACK_WEBHOOK_URL:
        print("[SLACK ERROR] Webhook URL not set in .env")
        return

    payload = {
        "text": message
    }

    try:
        response = requests.post(
            SLACK_WEBHOOK_URL,
            data=json.dumps(payload),
            headers={
                "Content-Type": "application/json"
            },
            timeout=5
        )

        if response.status_code != 200:
            print(f"[SLACK ERROR] {response.text}")

    except Exception as e:
        print(f"[SLACK ERROR] {e}")


# =========================================
# GET SEVERITY
# =========================================
def get_severity(z):

    if z >= 6:
        return "CRITICAL"
    elif z >= 4:
        return "HIGH"
    return "MEDIUM"


# =========================================
# GLOBAL ALERT
# =========================================
def alert_global(rate, avg, z):

    severity = get_severity(z)

    if severity not in ["HIGH", "CRITICAL"]:
        print(f"[IGNORED] GLOBAL {severity}")
        return

    msg = f"""
🚨 GLOBAL TRAFFIC ANOMALY

Severity: {severity}

Rate: {rate}
Average: {avg:.2f}
Z-Score: {z:.2f}
"""

    send_slack(msg)

    if send_email_alert:
        send_email_alert(
            subject=f"[{severity}] IDS Global Alert",
            message=msg
        )

    print(f"[GLOBAL ALERT SENT] {severity}")


# =========================================
# IP ALERT
# =========================================
def alert_anomaly(ip, rate, avg, z):

    severity = get_severity(z)

    if severity not in ["HIGH", "CRITICAL"]:
        print(f"[IGNORED] {ip} {severity}")
        return

    msg = f"""
🚨 IP ANOMALY DETECTED

Severity: {severity}

IP Address: {ip}
Rate: {rate}
Average: {avg:.2f}
Z-Score: {z:.2f}
"""

    send_slack(msg)

    if send_email_alert:
        send_email_alert(
            subject=f"[{severity}] Suspicious IP Detected",
            message=msg
        )

    print(f"[IP ALERT SENT] {ip} {severity}")
