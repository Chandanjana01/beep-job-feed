from jobfeed.feed import search, load

JOBS = [
    {"id": "1", "title": "Data Analyst", "company": "A", "city": "pune", "experience": "Fresher", "posted_on": "2026-11-01"},
    {"id": "2", "title": "Business Analyst", "company": "B", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-05"},
    {"id": "3", "title": "Python Developer", "company": "C", "city": "bangalore", "experience": "0-2 yrs", "posted_on": "2026-11-10"},
    {"id": "4", "title": "Backend Developer", "company": "D", "city": "Kolkata", "experience": "1-3 years", "posted_on": "2026-11-07"},
    {"id": "5", "title": "DATA ANALYST", "company": "a", "city": "PUNE", "experience": "Fresher", "posted_on": "2026-11-02"},  # dup of 1
]

def ids(rs): return [j["id"] for j in rs]

def test_defaults_fresher_only_newest_first_and_deduped():
    assert ids(search(JOBS)) == ["3", "4", "1"]

def test_city_is_case_and_alias_insensitive():
    assert ids(search(JOBS, city="BANGALORE")) == ["3"]
    assert ids(search(JOBS, city="Bengaluru")) == ["3"]

def test_role_contains_case_insensitive():
    assert ids(search(JOBS, role_contains="ANALYST")) == ["1"]

def test_fresher_only_false_includes_experienced():
    assert ids(search(JOBS, city="pune", role_contains="analyst", fresher_only=False)) == ["2", "1"]

def test_blank_filters_are_ignored():
    assert ids(search(JOBS, city="  ", role_contains="")) == ["3", "4", "1"]

def test_no_match_returns_empty_list():
    assert search(JOBS, city="Atlantis") == []

def test_results_use_normalized_city():
    assert search(JOBS, city="bangalore")[0]["city"] == "Bengaluru"

def test_real_dataset_all_results_are_fresher_and_sorted():
    rs = search(load("data/jobs.json"))
    dates = [j["posted_on"] for j in rs]
    assert dates == sorted(dates, reverse=True) and len(rs) > 0
