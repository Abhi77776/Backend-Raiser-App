# Backend Raiser App (Django)

A Django REST API backend for the Raiser App.

## Tech Stack
- **Language**: Python 3.10+
- **Framework**: Django, Django REST Framework
- **Database**: SQLite (dev)

## Repository Structure
```
.
├─ mcr/
│  ├─ manage.py
│  ├─ mcr/               # Django project settings, urls, wsgi/asgi
│  └─ api/               # App: models, serializers, views, urls
├─ .gitignore
└─ README.md
```

## Prerequisites
- Python 3.10+
- Git

## Quick Start (Windows PowerShell)
```powershell
# 1) Create & activate a virtual environment at repo root
python -m venv .venv
. .\.venv\Scripts\Activate.ps1

# 2) Install dependencies
pip install -r mcr/requirements.txt

# 3) (Optional) Create a .env file for secrets
#   Example variables that are commonly used:
#   DEBUG=True
#   SECRET_KEY=replace_me
#   ALLOWED_HOSTS=localhost,127.0.0.1

# 4) Apply migrations
python .\mcr\manage.py migrate

# 5) Create a superuser (optional)
python .\mcr\manage.py createsuperuser

# 6) Run the dev server
python .\mcr\manage.py runserver
```
Server runs at http://127.0.0.1:8000/

## Environment Variables
Use a `.env` file at the repository root (ignored by `.gitignore`). Common variables:
- `DEBUG`: `True`/`False`
- `SECRET_KEY`: a strong secret key
- `ALLOWED_HOSTS`: comma-separated hosts for deployment

Note: Ensure your `settings.py` reads from environment variables if needed.

## Managing Static/Media (Production)
- Run `python mcr/manage.py collectstatic` during deployment
- Configure `MEDIA_ROOT`, `STATIC_ROOT`, and serving via your web server or storage

## Running Tests
```powershell
pytest
# or
python .\mcr\manage.py test
```

## API Documentation
- App code lives in `mcr/api/`
- See `mcr/api/README.md` for endpoint notes

## Common Commands
```powershell
# Make migrations for changes in models
python .\mcr\manage.py makemigrations

# Apply migrations
python .\mcr\manage.py migrate

# Load initial data (if you have fixtures)
python .\mcr\manage.py loaddata fixture.json
```

## Deployment Notes
- Set `DEBUG=False`
- Set `ALLOWED_HOSTS`
- Provide a secure `SECRET_KEY`
- Configure a production DB (PostgreSQL recommended)
- Run `collectstatic`

## Contributing
1. Create a new branch
2. Make changes with clear commit messages
3. Open a Pull Request explaining the context and screenshots/logs if relevant

## License
Specify your license here (e.g., MIT). Add a `LICENSE` file if needed.
