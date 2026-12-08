# NOTES
- Broken: `normalize_city` alias lookup was case-sensitive ("Bangalore" missed the lowercase key).
- Broken: `min_years` used the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3; freshers were dropped.
- Broken: `dedupe` compared raw strings, so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" were not duplicates.
- Fixed: lowercase alias lookup; use first number (`nums[0]`); dedupe key is lowercased/whitespace-collapsed with normalized city.
- Added `search()` in `feed.py`: city (alias/case-insensitive), title keyword, fresher_only=True default, newest first, blank filters ignored.
- Added `jobfeed/api.py`: `GET /jobs?city=&q=` (+ optional `fresher_only`) returning `{count, results}`.
- Added tests for search and API in new files; original `tests/test_feed.py` is untouched.
- Discarded: no frontend, auth, or database (not needed). Not deployed yet.
