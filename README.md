# URL Shortener API

A FastAPI-based URL shortener that generates short links, stores them in PostgreSQL, and redirects visitors to their original URLs.

## Features

- Create short URLs from long URLs
- Generate unique 6-character short codes
- Redirect short codes to original destinations
- Health check endpoint for service and database validation
- PostgreSQL-backed persistence via SQLAlchemy
- Docker support for containerized deployment

## Tech Stack

- Python 3.12
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- Uvicorn
- Pytest
- Docker

## Project Structure

```text
.
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── schemas.py
├── tests/
│   └── test_api.py
├── .env
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pytest.ini
├── requirements.txt
├── README.md
└── venv/
```

## Prerequisites

Before you begin, make sure you have:

- Python 3.12+
- pip
- PostgreSQL database
- Docker (optional, for containerized run)
- Git

## Local Setup

1. Clone the repository:

```bash
git clone <repository-url>
cd url_shortner_LOBB
```

2. Create and activate a virtual environment:

On Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with your database connection string:

```env
DATABASE_URL=postgresql://username:password@host:5432/database_name?sslmode=require
```

Example:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/url_shortener
```

> The application reads the environment variable named `DATABASE_URL` from `.env` using `pydantic-settings`.

5. Start the FastAPI app:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

The API will be available at:

- http://localhost:8001

## Docker Setup

1. Build the image:

```bash
docker build -t url-shortener .
```

2. Run the container with your environment file:

```bash
docker run --rm --env-file .env -p 8001:8001 url-shortener
```

The app will run on port `8001`.

## API Endpoints

### 1) Root check

```http
GET /
```

Response:

```json
{
  "message": "URL Shortener API is running"
}
```

### 2) Health check

```http
GET /health
```

Response:

```json
{
  "status": "database connected"
}
```

### 3) Shorten a URL

```http
POST /shorten
```

Request body:

```json
{
  "url": "https://www.google.com"
}
```

Response:

```json
{
  "short_code": "AbC123",
  "short_url": "http://localhost:8001/AbC123"
}
```

### 4) Redirect to original URL

```http
GET /{short_code}
```

Example:

```http
GET /AbC123
```

This responds with a `307` redirect to the original URL.

## Example Usage

### Using curl

```bash
curl -X POST "http://localhost:8001/shorten" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.google.com"}'
```

### Using Python requests

```python
import requests

response = requests.post(
    "http://localhost:8001/shorten",
    json={"url": "https://www.google.com"}
)

print(response.json())
```

## Database

The project uses SQLAlchemy models with a PostgreSQL database configured through `DATABASE_URL`.

Database model:

- `URL` table
  - `id` (primary key)
  - `original_url`
  - `short_code` (unique)
  - `created_at`

The database tables are created automatically on startup by:

```python
Base.metadata.create_all(bind=engine)
```

## Testing

Run the test suite:

```bash
pytest
```

The tests cover:

- root endpoint returns the expected message
- shortening a valid URL returns a generated short code
- invalid URLs are rejected with validation errors
- missing short codes return a 404 response
