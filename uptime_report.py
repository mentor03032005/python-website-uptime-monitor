
import csv
import os
from collections import defaultdict


def generate_uptime_report():
    filename = "uptime.csv"

    if not os.path.exists(filename):
        print("No uptime data found.")
        return

    reports = defaultdict(list)

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            reports[row["website"]].append(row)

    print("\nWEBSITE UPTIME REPORT")
    print("=====================")

    for website, records in reports.items():
        total = len(records)

        successful = sum(
            1 for row in records
            if row["status_code"].isdigit()
            and 200 <= int(row["status_code"]) < 400
        )

        uptime = (successful / total) * 100

        response_times = [
            float(row["response_time_ms"])
            for row in records
            if row["response_time_ms"]
        ]

        average = (
            sum(response_times) / len(response_times)
            if response_times else 0
        )

        print(f"\nWebsite: {website}")
        print(f"Total checks: {total}")
        print(f"Successful checks: {successful}")
        print(f"Uptime: {uptime:.2f}%")
        print(f"Average response: {average:.2f} ms")
