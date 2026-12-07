
import requests


class WebsiteCheck:

    def __init__(self, url):
        self.url = url

    def check(self):
        try:
            response = requests.get(self.url, timeout=5)

            response_time = response.elapsed.total_seconds() * 1000

            if response.status_code >= 500:
                status = "FAIL"
                detail = f"Server Error: {response.status_code}"

            elif response.status_code >= 400:
                status = "WARN"
                detail = f"HTTP Warning: {response.status_code}"

            elif response_time > 2000:
                status = "WARN"
                detail = "Slow response"

            else:
                status = "OK"
                detail = "Website responding normally"

            return {
                "name": self.url,
                "status": status,
                "status_code": response.status_code,
                "response_time_ms": round(response_time, 2),
                "detail": detail
            }

        except requests.exceptions.Timeout:
            return self.failed("Request timed out")

        except requests.exceptions.ConnectionError:
            return self.failed("Connection failed")

        except requests.exceptions.RequestException as error:
            return self.failed(str(error))

    def failed(self, reason):
        return {
            "name": self.url,
            "status": "FAIL",
            "status_code": None,
            "response_time_ms": None,
            "detail": reason
        }

    def run(self):
        return self.check()
