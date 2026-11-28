"""Regression tests for the website backend. Run: python3 test_server.py"""
from server import health, route


def test_health():
    assert health() == {"status": "ok"}, "GET /api/health must report ok"


def test_route():
    assert route("/api/health") == {"status": "ok"}
    assert "message" in route("/")


if __name__ == "__main__":
    test_health()
    test_route()
    print("all backend tests passed")
