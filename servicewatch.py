from http.client import HTTPConnection, HTTPException
import socket
from time import perf_counter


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

if __name__ == "__main__":
    print(check_tcp("127.0.0.1", 8000))
    print(check_http("127.0.0.1", 8000, "/does-not-exist"))
