

import time
import socket
import threading
import urllib.request
import yaml

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


CONFIG_FILE = "sites.yaml"

website_status = {}
status_lock = threading.Lock()


# Prefer IPv4 addresses before IPv6
original_getaddrinfo = socket.getaddrinfo


def ipv4_first_getaddrinfo(*args, **kwargs):
    results = original_getaddrinfo(*args, **kwargs)

    return sorted(
        results,
        key=lambda item: item[0] != socket.AF_INET
    )


socket.getaddrinfo = ipv4_first_getaddrinfo


def load_config():
    """Read monitoring configuration from YAML file."""

    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def check_website(url, timeout):
    """Check website availability and response time."""

    start_time = time.time()

    try:
        request = urllib.request.Request(
            url,
            method="GET",
            headers={
                "User-Agent": "StatusBoard/1.0"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=timeout
        ) as response:

            response_time = time.time() - start_time

            return {
                "up": 1,
                "response_time": round(response_time, 3),
                "status_code": response.status,
                "error": ""
            }

    except Exception as error:

        response_time = time.time() - start_time

        error_message = f"{type(error).__name__}: {error}"

        print(f"Website check failed for {url}: {error_message}")

        return {
            "up": 0,
            "response_time": round(response_time, 3),
            "status_code": 0,
            "error": error_message
        }


def monitor_websites():
    """Continuously monitor configured websites."""

    while True:

        interval = 30

        try:
            config = load_config()

            interval = config.get("interval_seconds", 30)
            timeout = config.get("timeout_seconds", 15)

            for site in config.get("sites", []):

                name = site["name"]
                url = site["url"]

                result = check_website(url, timeout)

                with status_lock:
                    website_status[name] = {
                        "url": url,
                        **result
                    }

                status = "UP" if result["up"] else "DOWN"

                print(f"{name}: {status}")

        except Exception as error:
            print(f"Monitoring error: {error}")

        time.sleep(interval)


class StatusBoardHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()

            with status_lock:
                results = dict(website_status)

            html = "<h1>Status Board</h1>"

            for name, data in results.items():

                status = "UP" if data["up"] else "DOWN"

                html += f"<p>{name}: {status}</p>"

            self.wfile.write(html.encode())

        elif self.path == "/healthz":

            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()

            self.wfile.write(b"Application is healthy")

        elif self.path == "/metrics":

            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4")
            self.end_headers()

            with status_lock:
                results = dict(website_status)

            metrics = ""

            for name, data in results.items():

                metrics += (
                    f'status_board_up{{site="{name}"}} '
                    f'{data["up"]}\n'
                )

                metrics += (
                    f'status_board_check_seconds{{site="{name}"}} '
                    f'{data["response_time"]}\n'
                )

            self.wfile.write(metrics.encode())

        else:

            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


def main():

    monitor_thread = threading.Thread(
        target=monitor_websites,
        daemon=True
    )

    monitor_thread.start()

    server = ThreadingHTTPServer(
        ("0.0.0.0", 5000),
        StatusBoardHandler
    )

    print("Status Board running on port 5000")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nStatus Board stopped.")

    finally:
        server.server_close()


if __name__ == "__main__":
    main()
