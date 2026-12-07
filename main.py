
import argparse
import json

from website_monitor import WebsiteCheck
from uptime_logger import save_uptime
from uptime_report import generate_uptime_report


def load_config():
    with open("config.json", "r") as file:
        return json.load(file)


def main():
    parser = argparse.ArgumentParser(
        description="Website Uptime Monitor"
    )

    parser.add_argument(
        "--uptime",
        action="store_true",
        help="Show website uptime report"
    )

    args = parser.parse_args()

    if args.uptime:
        generate_uptime_report()
        return

    config = load_config()
    results = []

    colors = {
        "OK": "\033[92m",
        "WARN": "\033[93m",
        "FAIL": "\033[91m"
    }

    reset = "\033[0m"

    for url in config["sites"]:
        check = WebsiteCheck(url)
        result = check.run()
        results.append(result)

        color = colors.get(result["status"], reset)

        print(
            f'{color}{result["status"]}: '
            f'{result["name"]} - '
            f'{result["detail"]}{reset}'
        )

    save_uptime(results)

    print("\nWebsite uptime data saved to uptime.csv!")


if __name__ == "__main__":
    main()
