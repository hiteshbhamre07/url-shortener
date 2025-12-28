# URL Shortener (FastAPI)

Built as part of a backend assignment.

## What works
- Accepts a long URL and returns a short one
- Redirects short URL to original
- Tracks number of redirects

## Design choices
- In-memory dictionary used as storage (as required)
- No database, auth, or rate limiting
- Data resets on server restart

## Run locally
pip install -r requirements.txt
uvicorn app:app --reload

## Sample request
curl -X POST http://localhost:8000/shorten \
-H "Content-Type: application/json" \
-d '{"long_url":"https://example.com"}'
