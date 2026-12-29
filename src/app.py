"""
Notify Service — synthetic demo service for SRE Standards reporting.
A higher-maturity example: health/readiness, metrics, graceful shutdown,
timeouts and retries are all wired up.
"""
import logging
import signal
import sys
from flask import Flask, jsonify, request
import requests
from tenacity import retry, stop_after_attempt, wait_exponential

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

WEBHOOK_URL = "https://webhook.example.com/deliver"
_shutting_down = False


def _handle_sigterm(signum, frame):
    global _shutting_down
    _shutting_down = True
    logger.info("SIGTERM received — draining")
    sys.exit(0)


signal.signal(signal.SIGTERM, _handle_sigterm)


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/ready")
def ready():
    if _shutting_down:
        return jsonify({"status": "draining"}), 503
    return jsonify({"status": "ready"}), 200


@app.route("/metrics")
def metrics():
    return "# HELP notify_requests_total Total notify requests\nnotify_requests_total 0\n", 200, {"Content-Type": "text/plain"}


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
def deliver_webhook(payload):
    return requests.post(WEBHOOK_URL, json=payload, timeout=5)


def format_sms_channel(payload):
    """Build an SMS notification payload (demo PR change)."""
    return {"channel": "sms", "to": payload.get("phone"), "body": payload.get("message", "")}


@app.route("/api/notify", methods=["POST"])
def notify():
    payload = request.get_json() or {}
    resp = deliver_webhook(payload)
    return jsonify({"delivered": resp.status_code == 200}), resp.status_code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
