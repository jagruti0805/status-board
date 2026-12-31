

import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from unittest.mock import MagicMock

import pytest

from app import app as status_app


# Test 1: Website UP hone par correct status return hona chahiye
def test_check_website_returns_up(monkeypatch):
    response = MagicMock()
    response.__enter__.return_value.status = 200

    monkeypatch.setattr(
        status_app.urllib.request,
        "urlopen",
        lambda *args, **kwargs: response,
    )

    result = status_app.check_website("https://example.com", 5)

    assert result["up"] == 1
    assert result["status_code"] == 200


# Test 2: Connection fail hone par website DOWN return honi chahiye
def test_check_website_returns_down(monkeypatch):
    def failed_request(*args, **kwargs):
        raise urllib.error.URLError("Connection failed")

    monkeypatch.setattr(
        status_app.urllib.request,
        "urlopen",
        failed_request,
    )

    result = status_app.check_website("https://example.com", 5)

    assert result["up"] == 0
    assert result["status_code"] == 0
    assert "error" in result


# Local HTTP server fixture for endpoint testing
@pytest.fixture
def test_server():
    server = ThreadingHTTPServer(
        ("127.0.0.1", 0),
        status_app.StatusBoardHandler,
    )

    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


# Test 3: Health endpoint
def test_healthz_endpoint(test_server):
    response = urllib.request.urlopen(
        f"{test_server}/healthz"
    )

    assert response.status == 200
    assert response.read().decode() == "Application is healthy"


# Test 4: Prometheus metrics endpoint
def test_metrics_endpoint(test_server):
    with status_app.status_lock:
        status_app.website_status.clear()
        status_app.website_status["TestSite"] = {
            "up": 1,
            "response_time": 0.25,
            "status_code": 200,
        }

    response = urllib.request.urlopen(
        f"{test_server}/metrics"
    )

    body = response.read().decode()

    assert response.status == 200
    assert 'status_board_up{site="TestSite"} 1' in body
    assert 'status_board_check_seconds{site="TestSite"} 0.25' in body


# Test 5: Homepage
def test_homepage_endpoint(test_server):
    response = urllib.request.urlopen(test_server)

    body = response.read().decode()

    assert response.status == 200
    assert "Status Board" in body
