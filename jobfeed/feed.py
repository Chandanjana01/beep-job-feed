"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            " ".join(j["company"].lower().split()),
            " ".join(j["title"].lower().split()),
            normalize_city(j["city"]).lower(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role keyword and fresher status; newest first.

    - city: matched after normalization, so "bangalore" finds Bengaluru posts.
    - role_contains: case-insensitive substring match on the job title.
    - fresher_only: defaults to True.
    Blank/whitespace city or role means "no filter".
    """
    city_key = normalize_city(city).lower() if city and city.strip() else None
    role_key = role_contains.strip().lower() if role_contains and role_contains.strip() else None

    out = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue
        if city_key and normalize_city(j["city"]).lower() != city_key:
            continue
        if role_key and role_key not in j["title"].lower():
            continue
        out.append(dict(j, city=normalize_city(j["city"])))
    # ISO dates sort correctly as strings; sorted() is stable, so ties keep input order.
    return sorted(out, key=lambda j: j.get("posted_on") or "", reverse=True)
