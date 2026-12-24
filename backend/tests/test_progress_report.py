from fastapi.testclient import TestClient

from backend.progress.database import Base, engine
from backend.progress.main import app

Base.metadata.create_all(bind=engine)
client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_completion_summary_and_assessment():
    learner_id = 9901
    for course_id in (1, 2, 3):
        status = "Completed" if course_id == 1 else "In Progress" if course_id == 2 else "Not Started"
        percentage = 100 if status == "Completed" else 50 if status == "In Progress" else 0
        response = client.post(
            f"/progress/{learner_id}/courses",
            json={"course_id": course_id, "status": status, "progress_percentage": percentage},
        )
        assert response.status_code == 201

    assessment = client.post("/assessments/results", json={
        "learner_id": learner_id,
        "course_id": 1,
        "score": 85,
        "maximum_marks": 100,
        "assessment_date": "2026-12-24",
    })
    assert assessment.status_code == 201
    assert assessment.json()["percentage"] == 85

    summary = client.get(f"/progress/{learner_id}/summary")
    assert summary.status_code == 200
    body = summary.json()
    assert body["total_courses"] == 3
    assert body["completed_courses"] == 1
    assert body["completion_percentage"] == 33.33


def test_completed_course_requires_100_percent():
    response = client.post("/progress/9902/courses", json={
        "course_id": 10,
        "status": "Completed",
        "progress_percentage": 90,
    })
    assert response.status_code == 422


def test_assessment_score_cannot_exceed_maximum():
    response = client.post("/assessments/results", json={
        "learner_id": 9903,
        "course_id": 10,
        "score": 101,
        "maximum_marks": 100,
        "assessment_date": "2026-12-24",
    })
    assert response.status_code == 422
