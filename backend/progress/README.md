# Progress Tracking and Reports Module

FastAPI module for learner course progress, assessment results, completion summaries, and final reports.

## Run

```powershell
cd backend/progress
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ../..
uvicorn progress.main:app --app-dir backend --reload
```

SQLite is used by default. Set `DATABASE_URL` to a PostgreSQL URL for PostgreSQL, for example:

```powershell
$env:DATABASE_URL="postgresql+psycopg://user:password@localhost:5432/learning_system"
```

## API

- `POST /progress/{learner_id}/courses`
- `GET /progress/{learner_id}`
- `PUT /progress/{learner_id}/courses/{course_id}`
- `POST /assessments/results`
- `GET /assessments/{learner_id}`
- `GET /progress/{learner_id}/summary`
- `GET /reports/{learner_id}`

Open `http://127.0.0.1:8000/docs` for Swagger UI.

## Integration

This module only creates progress, assessment, and report tables. It does not create Learner or Course tables. Optional integration endpoints can be configured through environment variables:

- `LEARNER_PROFILE_API_URL`
- `SKILL_GAP_API_URL`
- `RECOMMENDATIONS_API_URL`

When configured, the report routes call `/learners/{learner_id}`, `/skill-gap/{learner_id}`, and `/recommendations/{learner_id}` respectively.
