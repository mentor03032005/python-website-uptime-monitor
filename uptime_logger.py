
import csv
import os
from datetime import datetime


def save_uptime(results):
    filename = "uptime.csv"

    file_exists = os.path.exists(filename)
    file_empty = not file_exists or os.path.getsize(filename) == 0

    with open(filename, "a", newline="") as file:
        fieldnames = [
            "timestamp",
            "website",
            "status",
            "status_code",
            "response_time_ms",
            "detail"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file_empty:
            writer.writeheader()

        timestamp = datetime.now().isoformat()

        for result in results:
            if "response_time_ms" in result:
                writer.writerow({
                    "timestamp": timestamp,
                    "website": result["name"],
                    "status": result["status"],
                    "status_code": result["status_code"],
                    "response_time_ms": result["response_time_ms"],
                    "detail": result["detail"]
                })
