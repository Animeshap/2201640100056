# URL Shortener Microservice

A simple **HTTP URL Shortener Microservice** built with **FastAPI** and **SQLite**. This service provides URL shortening functionality along with basic analytics capabilities (click count, referrer, user agent, and more).

---

## Features

* Create shortened URLs with optional custom shortcode.
* Define link validity (expiry in minutes). Defaults to 30 minutes.
* Redirect to original URL when accessing the shortened link.
* Retrieve detailed statistics for each short URL (click count, referrer, IP, user agent, timestamp).
* Middleware-based request logging.
* Proper error handling with clear status codes.

---

## Project Structure

```
url_shortener/
├─ main.py                # FastAPI app and routes
├─ database.py            # Database engine and session handling
├─ models.py              # SQLAlchemy ORM models
├─ schemas.py             # Pydantic schemas for request/response
├─ crud.py                # Database operations (create, fetch, click logging)
├─ utils.py               # Helper utilities (shortcode generation)
├─ logging_middleware.py  # Custom logging middleware
├─ requirements.txt       # Python dependencies
└─ README.md              # Project documentation
```

---

## Setup & Installation

1. Clone the repository or copy the project files.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Run the FastAPI server:

   ```bash
   uvicorn url_shortener.main:app --reload --port 8000
   ```

---

## API Endpoints

### 1. Create Short URL

**POST** `/shorturls`

```json
{
  "url": "https://example.com/very/long/path",
  "validity": 30,
  "shortcode": "abcd1"
}
```

**Response (201):**

```json
{
  "short_link": "http://localhost:8000/abcd1",
  "expiry": "2025-01-03T10:30:02"
}
```

### 2. Redirect to Original URL

**GET** `/{shortcode}`

* Redirects (302) to the original URL if valid.
* Returns `404` if shortcode not found.
* Returns `410` if expired.

### 3. Retrieve Short URL Statistics

**GET** `/shorturls/{shortcode}`

```json
{
  "original_url": "https://example.com/very/long/path",
  "shortcode": "abcd1",
  "created_at": "2025-01-03T10:00:00",
  "expiry_at": "2025-01-03T10:30:00",
  "total_clicks": 3,
  "clicks": [
    {
      "timestamp": "2025-01-03T10:05:00",
      "ip": "127.0.0.1",
      "referrer": "https://google.com",
      "user_agent": "Mozilla/5.0"
    }
  ]
}
```

---

## Logging

* All requests and responses are logged using `LoggingMiddleware`.
* Logs include request path, status code, and processing time.

---

## Future Improvements

* Replace SQLite with PostgreSQL/Redis for production scalability.
* Add geolocation for clicks (country/city tracking).
* Add authentication (API keys or OAuth).
* Add rate limiting and caching.
* Containerize with Docker.

---

## License

This project is provided as part of a coding evaluation and is for educational/demo purposes.
