import time
from blocker import blocked_ips, unblock_ip, BLOCK_DURATION

def cleanup_expired():
    now = time.time()

    expired = [
        ip for ip, ts in blocked_ips.items()
        if now - ts > BLOCK_DURATION
    ]

    for ip in expired:
        print(f"[AUTO-UNBAN] {ip}")
        unblock_ip(ip)
