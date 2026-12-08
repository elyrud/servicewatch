from http.client import HTTPConnection, HTTPException
import socket
import argparse
from time import perf_counter, sleep

def check_tcp(host, port, timeout=3):
    """Try to connect to a TCP port and report the result."""
    started = perf_counter()

    try:
        with socket.create_connection((host, port), timeout=timeout):
            elapsed_ms = (perf_counter() - started) * 1000
            return f"UP - {host}:{port} connected in {elapsed_ms:.1f} ms"
    except ConnectionRefusedError:
        return f"DOWN - {host}:{port} refused the connection"
    except TimeoutError:
        return f"DOWN - {host}:{port} timed out"
    except OSError as error:
        return f"DOWN - {host}:{port} connection failed ({error})"

def check_http(host, port, path="/", timeout=3):
    """Check whether a page returns HTTP 200."""
    connection = HTTPConnection(host, port, timeout=timeout)

    try:
        connection.request("GET", path)
        response = connection.getresponse()

        if response.status == 200:
            return f"UP - HTTP {response.status} {response.reason}"

        return f"UNHEALTHY - HTTP {response.status} {response.reason}"
    except (OSError, HTTPException) as error:
        return f"DOWN - HTTP request failed ({error})"
    finally:
        connection.close()

def main():
    parser = argparse.ArgumentParser(description="Check a TCP port and an HTTP page.")
    parser.add_argument("--host", default="127.0.0.1", help="Host to check")
    parser.add_argument("--port", type=int, default=8000, help="Port to check")
    parser.add_argument("--path", default="/", help="HTTP path to request")
    parser.add_argument("--interval", type=int, help="Seconds between checks")
    args = parser.parse_args()

    if args.interval is not None and args.interval < 1:
        parser.error("--interval must be at least 1 second")

    try:
        while True:
            print(check_tcp(args.host, args.port))
            print(check_http(args.host, args.port, path=args.path))

            if args.interval is None:
                break

            sleep(args.interval)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    main()
