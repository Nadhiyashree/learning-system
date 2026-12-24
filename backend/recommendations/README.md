# Learning Recommendation Module

FastAPI module for course management, course-to-skill mappings, learning materials, and rule-based learner recommendations.

## Run

```powershell
cd backend/recommendations
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ../..
cd backend
$env:DATABASE_URL = "postgresql+psycopg://user:password@localhost:5432/learning_system"
uvicorn recommendations.main:app --reload
```

For local testing, SQLite is the default (`learning_recommendations.db`). Open Swagger UI at `http://127.0.0.1:8000/docs`.

## Integration contract

The module reuses the existing Skill entity through `skill_id` values. It does not create a duplicate Learner or Skill table. Learner course completion state is stored separately in `learner_course_progress`.

Pass missing skills to recommendation endpoints as repeated `missing_skills` values and align repeated `skill_ids` values. An `ID:name` pair is also supported, for example:

`GET /recommendations/101?missing_skills=1:Statistics&missing_skills=2:Power%20BI&missing_skills=3:Data%20Visualization&target_role=Data%20Analyst`

The recommendation engine:

1. orders missing skills in request order;
2. selects the first unmapped-complete course for each skill;
3. removes duplicate courses across skills;
4. skips completed courses;
5. returns a message when no course can be recommended.

Course, mapping, material, recommendation, and learning-path endpoints are exposed through the module router. Predefined example mapping IDs for Statistics, Power BI, and Data Visualization are 1, 2, and 3.
