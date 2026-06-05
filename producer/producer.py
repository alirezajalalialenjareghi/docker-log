import os
import time
import random
from datetime import datetime

LOG_FILE = "/shared/logs.txt"
INTERVAL = int(os.getenv("LOG_INTERVAL", "2"))

messages = {
    "INFO": [
        "User logged in",
        "Request processed",
        "File uploaded"
    ],
    "WARNING": [
        "Disk usage is high",
        "Memory usage is high",
        "Slow response detected"
    ],
    "ERROR": [
        "Database connection failed",
        "Service unavailable",
        "Unexpected exception"
    ]
}

sequence = 1

print("Producer started...")

while True:
    level = random.choice(["INFO", "WARNING", "ERROR"])

    message = random.choice(messages[level])

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_line = (
        f"{timestamp} | {level} | "
        f"#{sequence} | {message}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(log_line)

    print(log_line.strip())

    sequence += 1

    time.sleep(INTERVAL)
