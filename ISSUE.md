# Issues to close

1. **Bug (Open — 3/3 tests failing in `tests/test_feed.py`):** freshers are missing from the feed. "0-2 yrs" and "1-3 years" posts are judged on the wrong number, and city/duplicate cleaning is case-sensitive and does not strip URL tracking parameters. Make all tests in `tests/` pass without editing the tests.
   - `normalize_city` (`jobfeed/feed.py`, `test_city_aliases_ignore_case`): `CITY_ALIASES` uses lowercase keys, but `c = city.strip()` is not lowercased before lookup, so `"Bangalore"` returns `"Bangalore"` instead of `"Bengaluru"`.
   - `min_years` (`jobfeed/feed.py`, `test_min_years_takes_the_lowest_number`): returns `int(nums[-1])` (the highest/last number) instead of the lowest number, so `"0-2 yrs"` returns `2` instead of `0` (and `"1-3 years"` returns `3`), causing `is_fresher` (`y <= 1`) to filter them out.
   - `dedupe` (`jobfeed/feed.py`, `test_dedupe_ignores_case_and_tracking_params`): builds keys from raw `(j["company"], j["title"], j["city"])` without case-folding, city normalization, or stripping URL tracking query parameters (e.g. `?utm_source=feed`), so duplicates like `"Data Analyst"`/`"Pune"` and `"DATA ANALYST"`/`"pune"` are not collapsed (`len(dedupe([a, b])) == 2` instead of `1`).
2. **Backend track:** add `search(jobs, city=None, role_contains=None, fresher_only=True)` to `jobfeed/feed.py` and expose it as a small HTTP endpoint `GET /jobs?city=Pune&q=analyst` (any framework). Return JSON sorted newest first.
3. **Frontend track:** build one mobile-first page that shows the fresher feed from `data/jobs.json` with a city filter and a search box. Deploy it (Vercel, Netlify, GitHub Pages...) and send the link.
4. In `NOTES.md`, write what broke, what you changed and anything you threw away (max 10 lines).

We run our own hidden tests on your code, so please keep the function names above.
