from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi import FastAPI

from backend.skill_analysis.database import Base, get_db
from backend.skill_analysis.gap_analyzer import analyze_skill_gap
from backend.skill_analysis.routes import router


def test_gap_analyzer_calculates_case_insensitive_unique_skills():
    matching, missing, coverage, gap = analyze_skill_gap(
        ["Python", "SQL", "Excel", "Statistics", "Power BI", "Data Visualization"],
        ["python", "SQL", "Excel", "excel"],
    )

    assert matching == ["Python", "SQL", "Excel"]
    assert missing == ["Statistics", "Power BI", "Data Visualization"]
    assert coverage == 50
    assert gap == 50


def test_gap_analyzer_handles_no_required_skills():
    assert analyze_skill_gap([], ["Python"]) == ([], [], 0.0, 0.0)


def test_role_and_skill_gap_api():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app = FastAPI()
    app.state.learner_profile_provider = lambda learner_id: {
        "learner_id": learner_id,
        "target_role": "Data Analyst",
        "skills": ["Python", "SQL", "Excel"],
    }
    app.include_router(router)
    app.dependency_overrides[get_db] = override_db

    client = TestClient(app)

    role_response = client.post(
        "/roles",
        json={"role_name": "Data Analyst", "description": "Analyzes data"},
    )
    assert role_response.status_code == 201
    role_id = role_response.json()["role_id"]

    for skill in ["Python", "SQL", "Excel", "Statistics", "Power BI", "Data Visualization"]:
        response = client.post(
            f"/roles/{role_id}/required-skills",
            json={"skill_name": skill, "importance_level": "medium"},
        )
        assert response.status_code == 201

    duplicate = client.post(
        f"/roles/{role_id}/required-skills",
        json={"skill_name": "python", "importance_level": "high"},
    )
    assert duplicate.status_code == 409

    analysis = client.get("/skill-analysis/101")
    assert analysis.status_code == 200
    assert analysis.json() == {
        "learner_id": 101,
        "target_role": "Data Analyst",
        "total_required_skills": 6,
        "matching_skills": ["Python", "SQL", "Excel"],
        "missing_skills": ["Statistics", "Power BI", "Data Visualization"],
        "coverage_percentage": 50.0,
        "gap_percentage": 50.0,
    }
