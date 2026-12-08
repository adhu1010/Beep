# Notes
- **What broke:** `normalize_city` missed capitalized aliases (`"Bangalore"`), `min_years` took `nums[-1]` (excluding `"0-2 yrs"` and `"1-3 years"`), and `dedupe` used raw case-sensitive keys without normalizing cities.
- **What changed:**
  - Fixed `normalize_city`, `min_years`, and `dedupe`, and added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py`.
  - Added FastAPI backend in `app.py` (`GET /`, `GET /jobs`) loading `data/jobs.json` relative to `Path(__file__)`.
  - Added API tests in `tests/test_search_api.py` and listed dependencies in `requirements.txt`.
- **Left out:** Frontend track, database, pagination, and `vercel.json`.
