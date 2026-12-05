import pytest 
import requests

BASE_URL = "http://127.0.0.1:8000"

@pytest.mark.smoke
@pytest.mark.api
def test_health_endpoint():
    res = requests.get(f"{BASE_URL}/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"

@pytest.mark.api
def test_postgres_integration():
    res = requests.get(f"{BASE_URL}/db-check")
    assert res.status_code == 200
    assert res.json()["db_connected"] is True

@pytest.mark.api
def test_redis_integration():
    res = requests.get(f"{BASE_URL}/cache-check")
    assert res.status_code == 200
    assert res.json()["redis_value"] == "pong"
