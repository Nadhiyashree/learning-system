# Skill Gap Analysis Module

This module implements job-role required-skill management and learner skill-gap analysis.

It does not create or modify learner profile or `Skill` entities. Member 2 must provide a learner profile provider that returns:

```json
{
  "learner_id": 101,
  "target_role": "Data Analyst",
  "skills": ["Python", "SQL", "Excel"]
}
```

## Mounting

Create the tables and include the router in the shared FastAPI app:

```python
from fastapi import FastAPI
from backend.skill_analysis.database import Base, engine
from backend.skill_analysis.routes import router

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.state.learner_profile_provider = member2_get_learner_profile
app.include_router(router)
```

Set `DATABASE_URL` to the shared PostgreSQL URL. The provider can call Member 2's service or shared database; it must not be implemented by this module.

## API

- `POST /roles`
- `GET /roles`
- `GET /roles/{role_id}`
- `PUT /roles/{role_id}`
- `POST /roles/{role_id}/required-skills`
- `GET /roles/{role_id}/required-skills`
- `GET /skill-analysis/{learner_id}`

Matching is case-insensitive and duplicate required or available skills are ignored.
