# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Run the API
`pip install -r requirements.txt && python -m uvicorn jobfeed.api:app`, then open http://127.0.0.1:8000/docs

## Live URL
https://beep-job-feed-o8bx.onrender.com/jobs?city=Pune&q=analyst
