import os
import time
import json

from detector import handle_event


# =========================
# LOG FILE
# =========================
LOG_PATH = os.getenv(
    "LOG_PATH",
    "/var/log/nginx/hng-access.log"
)


# =========================
# PARSE JSON LOG LINE
# =========================
def parse_line(line):

    try:
        return json.loads(line)

    except json.JSONDecodeError:
        return None


# =========================
# NORMALIZE EVENT
# =========================
def process_event(log):

    return {
        "ip": log.get("source_ip") or "unknown",
        "timestamp": log.get("timestamp"),
        "method": log.get("method"),
        "path": log.get("path"),
        "status": int(log.get("status", 0)),
        "size": int(log.get("response_size", 0))
    }


# =========================
# FOLLOW FILE
# =========================
def follow(file):

    file.seek(0, os.SEEK_END)

    while True:

        line = file.readline()

        if not line:
            time.sleep(0.2)
            continue

        yield line


# =========================
# START MONITOR
# =========================
def start_monitor():

    print(f"[MONITOR] Watching: {LOG_PATH}")

    while True:

        try:

            with open(LOG_PATH, "r") as f:

                for line in follow(f):

                    log = parse_line(line)

                    if not log:
                        continue

                    event = process_event(log)

                    print(
                        f"[REQUEST] "
                        f"{event['ip']} "
                        f"{event['method']} "
                        f"{event['path']}"
                    )

                    handle_event(event)

        except Exception as e:

            print(f"[MONITOR ERROR] {e}")

            time.sleep(5)
