# API Documentation

This directory contains the Django app for the Backend Raiser API.

## Contents
- `models.py`: Data models
- `serializers.py`: DRF serializers
- `views.py`: API views
- `urls.py`: App routes
- `migrations/`: Database schema migrations

## Quick Start
```powershell
# Activate venv
. .\.venv\Scripts\Activate.ps1

# Install deps (from repo root)
pip install -r mcr/requirements.txt

# Apply migrations
python .\mcr\manage.py migrate

# Run server
python .\mcr\manage.py runserver
```

## Base URL
- Local development: `http://127.0.0.1:8000/`

## Endpoints
Add or adjust based on `urls.py` and `views.py`.

- GET `/api/health/`
  - Description: Health check endpoint
  - Response: `{ "status": "ok" }`

- Example CRUD (adjust names to your models):
  - GET `/api/items/` — list
  - POST `/api/items/` — create
  - GET `/api/items/{id}/` — retrieve
  - PUT `/api/items/{id}/` — update
  - PATCH `/api/items/{id}/` — partial update
  - DELETE `/api/items/{id}/` — delete

## Authentication
- If using DRF auth, document here (Token/JWT/Session)
- Include examples for headers and login endpoints if applicable

## Request/Response Examples
```http
GET /api/health/ HTTP/1.1
Host: 127.0.0.1:8000
Accept: application/json
```
```json
{
  "status": "ok"
}
```

## Versioning
- Recommend prefixing routes with `/api/` (already) and consider `/api/v1/` as the API stabilizes

## Testing
```powershell
pytest
# or
python .\mcr\manage.py test
```

## Notes
- Update this README when endpoints change
- Keep `urls.py` as the source of truth for route registration
