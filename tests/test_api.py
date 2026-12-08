from fastapi.testclient import TestClient
from jobfeed.api import app

c = TestClient(app)

def test_all_jobs_default():
    r = c.get("/jobs").json()
    assert r["count"] == len(r["results"]) > 0

def test_city_and_q():
    r = c.get("/jobs", params={"city": "pune", "q": "analyst"}).json()
    assert r["count"] == len(r["results"])
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r["results"])

def test_empty_params_do_not_filter():
    assert c.get("/jobs?city=&q=").json()["count"] == c.get("/jobs").json()["count"]

def test_unknown_city_returns_empty():
    assert c.get("/jobs?city=Atlantis").json() == {"count": 0, "results": []}

def test_invalid_bool_is_422():
    assert c.get("/jobs?fresher_only=maybe").status_code == 422
