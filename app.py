"""Educational Port Scanner - Flask backend.

For educational and authorized testing only.
"""
import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

PORTS = {
    21: {"name": "FTP", "description": "File Transfer Protocol"},
    22: {"name": "SSH", "description": "Secure Shell"},
    80: {"name": "HTTP", "description": "Hypertext Transfer Protocol"},
    443: {"name": "HTTPS", "description": "HTTP Secure"},
}

SCAN_TIMEOUT = 1.0  # seconds per port


def is_valid_target(target: str) -> bool:
    """Validate that the target is a resolvable hostname or valid IP."""
    target = (target or "").strip()
    if not target:
        return False
    # IP address?
    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        pass
    # Hostname? Must contain a dot and resolve.
    if "." not in target:
        return False
    try:
        socket.getaddrinfo(target, None)
        return True
    except socket.gaierror:
        return False


def scan_port(target: str, port: int) -> dict:
    """Probe a single TCP port on the target. Returns a result dict."""
    info = PORTS.get(port, {"name": str(port), "description": ""})
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(SCAN_TIMEOUT)
            result = sock.connect_ex((target, port))
            status = "open" if result == 0 else "closed"
    except (socket.gaierror, socket.timeout, OSError):
        status = "closed"
    return {
        "port": port,
        "name": info["name"],
        "description": info["description"],
        "status": status,
    }


def scan_target(target: str) -> dict:
    """Scan all configured ports on the target concurrently."""
    results = []
    with ThreadPoolExecutor(max_workers=len(PORTS)) as executor:
        futures = {
            executor.submit(scan_port, target, port): port for port in PORTS
        }
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda r: r["port"])
    open_count = sum(1 for r in results if r["status"] == "open")
    return {
        "target": target,
        "open_count": open_count,
        "closed_count": len(results) - open_count,
        "results": results,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json(silent=True) or {}
    target = (data.get("target") or "").strip()

    if not target:
        return jsonify({"error": "Please enter an IP address or domain."}), 400
    if not is_valid_target(target):
        return jsonify(
            {"error": "Invalid target. Enter a valid IP address or domain."}
        ), 400

    try:
        result = scan_target(target)
    except Exception:
        return jsonify({"error": "Scan failed. Please try a different target."}), 500

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
