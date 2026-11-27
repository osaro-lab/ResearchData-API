# ResearchData API

A Django REST Framework API for registering and managing research dataset metadata. The sample project uses fictional metadata only; it is not intended for storing patient records or sensitive research data.

## Features
- Create, list, retrieve, update and delete dataset records (CRUD).
- Validated dataset titles and non-negative record counts.
- Search and ordering support through DRF.
- Pagination and automated API tests.
- SQLite for quick local development; PostgreSQL via `DATABASE_URL` for deployment.

## Tech stack
Python 3.11+, Django, Django REST Framework, PostgreSQL, environment-based configuration.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows; use cp on macOS/Linux
python manage.py migrate
python manage.py runserver
```
Open `http://127.0.0.1:8000/api/datasets/`.

## Example request
```bash
curl -X POST http://127.0.0.1:8000/api/datasets/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Microscopy sample","description":"Demo only","source":"Training lab","record_count":42}'
```

## Test
```bash
python manage.py test
```

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET/POST | `/api/datasets/` | List or create |
| GET/PUT/PATCH/DELETE | `/api/datasets/{id}/` | Retrieve, edit or delete |

## Production notes
Set a strong `SECRET_KEY`, `DEBUG=False`, correct `ALLOWED_HOSTS`, and a PostgreSQL `DATABASE_URL`. Add authentication and role-based permissions before exposing write operations publicly. Never commit `.env` or credentials.
