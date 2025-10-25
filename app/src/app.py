import sys
import os
import logging
from flask import Flask, jsonify

# Add parent directory to Python path (for config import)
# flake8: noqa: E402
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.settings import config  # noqa: E402

# Initialise Flask app
app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=config.LOG_LEVEL,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


@app.route("/")
def home():
    """Root endpoint to confirm service is running."""
    app.logger.info("Home endpoint hit")
    return jsonify({"message": f"Welcome to {config.APP_NAME} API"}), 200


@app.route("/health")
def health():
    """Health check endpoint."""
    app.logger.info("Health check endpoint hit")
    return jsonify({"status": "healthy"}), 200


@app.route("/metrics")
def metrics():
    """Metrics endpoint placeholder (for Prometheus integration)."""
    app.logger.info("Metrics endpoint accessed")
    return jsonify({"requests_served": 1}), 200


if __name__ == "__main__":
    app.logger.info(f"Starting {config.APP_NAME} in {config.ENV} mode")

    # Only bind to all interfaces in development mode
    host = "0.0.0.0" if config.ENV == "development" else "127.0.0.1"  # nosec B104
    app.run(host=host, port=config.PORT, debug=config.DEBUG)
