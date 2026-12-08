from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import is_fresher, load, search

client = TestClient(app)


def test_root_endpoint():
    resp = client.get("/")
    assert resp.status_code == 200


def test_search_none_and_whitespace_inputs():
    jobs = load()
    baseline = search(jobs)
    assert len(baseline) > 0
    assert search(jobs, city="   ", role_contains="  ") == baseline

    resp_default = client.get("/jobs")
    resp_empty = client.get("/jobs", params={"city": "  ", "q": ""})
    assert resp_default.status_code == 200
    assert resp_empty.status_code == 200
    assert resp_default.json() == baseline
    assert resp_empty.json() == baseline


def test_jobs_city_aliases_and_role_filter():
    r_lower = client.get("/jobs", params={"city": "bangalore"})
    r_title = client.get("/jobs", params={"city": "Bangalore"})
    r_canon = client.get("/jobs", params={"city": "Bengaluru"})
    assert r_lower.status_code == 200
    assert r_lower.json() == r_title.json() == r_canon.json()
    assert len(r_lower.json()) > 0
    assert all(j["city"] == "Bengaluru" for j in r_lower.json())

    r_pune_lower = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    r_pune_upper = client.get("/jobs", params={"city": "pune", "q": "ANALYST"})
    assert r_pune_lower.status_code == 200
    assert r_pune_lower.json() == r_pune_upper.json()
    assert len(r_pune_lower.json()) > 0
    assert all(
        j["city"] == "Pune" and "analyst" in j["title"].lower()
        for j in r_pune_lower.json()
    )


def test_jobs_fresher_only_toggle():
    fresher = client.get("/jobs").json()
    all_jobs = client.get("/jobs", params={"fresher_only": False}).json()
    assert len(all_jobs) > len(fresher)
    assert all(is_fresher(j) for j in fresher)
    assert any(not is_fresher(j) for j in all_jobs)


def test_jobs_sorted_newest_first():
    jobs = client.get("/jobs", params={"fresher_only": False}).json()
    dates = [j["posted_on"] for j in jobs]
    assert dates == sorted(dates, reverse=True)
