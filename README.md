
# Python Website Uptime Monitor

A Python-based website monitoring tool that checks website availability, measures response time, handles connection errors, and generates uptime reports.

## Features

- Monitor multiple websites using Python Requests.
- Measure website response time in milliseconds.
- Classify website results as OK, WARN, or FAIL.
- Detect HTTP errors and slow responses.
- Handle request timeouts and connection errors.
- Save monitoring results in a CSV file.
- Calculate website uptime percentages.
- Calculate average response times.
- Continue running even when a website is unreachable.

## Technologies Used

- Python
- Requests
- CSV
- JSON
- Argparse
- Datetime

## Project Structure

```text
python-website-uptime-monitor/
│
├── main.py
├── website_monitor.py
├── uptime_logger.py
├── uptime_report.py
├── config.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/mentor03032005/python-website-uptime-monitor.git
```

Enter the project directory:

```bash
cd python-website-uptime-monitor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Edit `config.json` to add or remove websites you want to monitor.

Example:

```json
{
    "sites": [
        "https://google.com",
        "https://youtube.com",
        "https://github.com",
        "https://example.com"
    ]
}
```

## How to Run

Start the website monitoring program:

```bash
python main.py
```

Generate the uptime report:

```bash
python main.py --uptime
```

## Monitoring Results

The program classifies websites using three statuses:

- OK: Website is responding normally.
- WARN: Website returned an HTTP warning or responded slowly.
- FAIL: Website could not be reached or encountered a server error.

Monitoring results are saved in `uptime.csv`.

The uptime report displays:

- Total checks
- Successful checks
- Uptime percentage
- Average response time

## Error Handling and Testing

The project handles:

- Request timeouts.
- Connection errors.
- HTTP errors.
- Unreachable websites.
- Internet connection failures.

Testing included a deliberately invalid website URL and a Wi-Fi disconnection test to verify that the program continues running without crashing.

## Author

Osonu Afamefuna

Python Programming Project – SkillMe Week 3
