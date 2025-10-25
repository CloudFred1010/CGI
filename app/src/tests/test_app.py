import sys
import os
import pytest

# Ensure parent directory is on Python path (for local test discovery)
# flake8: noqa: E402
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app  # noqa: E402


@pytest.fixture
def client():
    """Flask test client fixture."""
    return app.test_client()


def test_health_endpoint(client):
    """Test that /health returns 200 OK and correct JSON payload."""
    response = client.get("/health")
    assert response.status_code == 200  # nosec B101
    assert response.json == {"status": "healthy"}  # nosec B101
