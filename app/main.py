import time
import threading

from database import init_db
from monitor import start_monitor


# =========================
# START IDS
# =========================
def start_ids():

    print(
        "[SYSTEM] Intrusion Detection System Starting...",
        flush=True
    )

    # =========================
    # INIT DATABASE
    # =========================
    init_db()

    print(
        "[DATABASE] SQLite initialized successfully",
        flush=True
    )

    # =========================
    # START MONITOR THREAD
    # =========================
    monitor_thread = threading.Thread(
        target=start_monitor,
        daemon=True
    )

    monitor_thread.start()

    print(
        "[MONITOR] Log watcher started",
        flush=True
    )

    print(
        "[SYSTEM] IDS is running...",
        flush=True
    )

    # =========================
    # KEEP CONTAINER ALIVE
    # =========================
    while True:

        time.sleep(5)

        print(
            "[HEARTBEAT] IDS active",
            flush=True
        )


# =========================
# ENTRY
# =========================
if __name__ == "__main__":

    start_ids()
