import time
import logging
import re
from collections import defaultdict

LOG_FILE = "server.log"
ALERT_LOG = "alerts.log"
FAILED_THRESHOLD = 3
CHECK_INTERVAL = 2  # seconds

# Setup alert logging
logging.basicConfig(
    filename=ALERT_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

failed_attempts = defaultdict(int)
alerted_ips = set()


def monitor_logs():
    print("=== Log Monitoring Started ===")

    with open(LOG_FILE, "r") as file:
        # Move to end of file
        file.seek(0, 2)

        while True:
            line = file.readline()

            if not line:
                time.sleep(CHECK_INTERVAL)
                continue

            process_line(line.strip())


def process_line(line):
    match = re.search(r"FAILED LOGIN from IP (\d+\.\d+\.\d+\.\d+)", line)

    if match:
        ip = match.group(1)
        failed_attempts[ip] += 1

        if failed_attempts[ip] >= FAILED_THRESHOLD and ip not in alerted_ips:
            alert(ip)


def alert(ip):
    message = f"Suspicious activity detected from IP {ip} (multiple failed logins)"
    print("ALERT:", message)
    logging.info(message)
    alerted_ips.add(ip)


if __name__ == "__main__":
    try:
        monitor_logs()
    except KeyboardInterrupt:
        print("\nLog monitoring stopped.")
