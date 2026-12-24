# Learner Profile Management API

## Setup

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Set a PostgreSQL URL for the shared database:

```powershell
$env:DATABASE_URL="postgresql+psycopg://USER:PASSWORD@HOST:5432/DATABASE"
uvicorn backend.main:app --reload
```

If `DATABASE_URL` is omitted, the module uses SQLite for local development.

Open Swagger UI at `http://127.0.0.1:8000/docs`.

## Endpoints

- `POST /learners/register`
- `GET /learners/{learner_id}`
- `PUT /learners/{learner_id}`
- `POST /learners/{learner_id}/skills`
- `GET /learners/{learner_id}/skills`
- `PUT /learners/{learner_id}/skills/{skill_id}`
- `DELETE /learners/{learner_id}/skills/{skill_id}`
- `PUT /learners/{learner_id}/target-role`
- `GET /learners/{learner_id}/target-role`
- `POST /learners/{learner_id}/completed-courses`
- `GET /learners/{learner_id}/completed-courses`

The module adds a shared `backend/database.py` configuration and does not modify the frontend.
