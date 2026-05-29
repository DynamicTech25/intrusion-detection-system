import json
import threading
import os

# =========================
# STORAGE SETUP
# =========================
os.makedirs("storage", exist_ok=True)

STATE_FILE = "storage/state.json"

lock = threading.Lock()


# =========================
# LOAD STATE
# =========================
def get_state():

    try:

        with open(STATE_FILE, "r") as f:

            data = json.load(f)

        # =========================
        # ENSURE STRUCTURE
        # =========================
        data.setdefault("global_rate", 0)
        data.setdefault("alerts", [])
        data.setdefault("blocked_ips", [])
        data.setdefault("status", "running")
        data.setdefault("traffic_history", [])

        return data

    except Exception:

        return {
            "global_rate": 0,
            "alerts": [],
            "blocked_ips": [],
            "status": "running",
            "traffic_history": []
        }


# =========================
# SAVE STATE
# =========================
def save_state(state):

    with lock:

        with open(STATE_FILE, "w") as f:

            json.dump(state, f, indent=4)
