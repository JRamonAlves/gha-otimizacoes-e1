from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_padrao():
    r = client.get("/primes/count")
    assert r.status_code == 200
    assert r.json() == {"limit": 1_000_000, "count": 78_498}


def test_limite_invalido():
    assert client.get("/primes/count", params={"limit": -1}).status_code == 422
    assert client.get("/primes/count", params={"limit": 500_000_001}).status_code == 422
