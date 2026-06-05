import os
import time

LOG_FILE = "/shared/logs.txt"
ALERT_FILE = "/shared/alerts.txt"

print("Consumer started...")

while not os.path.exists(LOG_FILE):
    print("Waiting for log file...")
    time.sleep(1)

with open(LOG_FILE, "r") as logfile:

    logfile.seek(0, 2)

    while True:

        line = logfile.readline()

        if not line:
            time.sleep(1)
            continue

        print(f"NEW LOG: {line.strip()}")

        if "WARNING" in line or "ERROR" in line:

            with open(ALERT_FILE, "a") as alertfile:
                alertfile.write(line)
