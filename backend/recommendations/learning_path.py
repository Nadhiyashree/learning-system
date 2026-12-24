from sqlalchemy.orm import Session

from .recommendation_engine import build_recommendations


def build_learning_path(
    db: Session,
    learner_id: int,
    missing_skills: list[str],
    skill_ids: list[int] | None = None,
) -> list[dict]:
    recommendations = build_recommendations(db, learner_id, missing_skills, skill_ids)
    return [
        {
            "skill": item["skill"],
            "skill_id": item["skill_id"],
            "course": item["course"],
            "course_id": item["course_id"],
            "course_description": item["course_description"],
            "duration": item["duration"],
            "learning_resource_link": item["learning_resource_link"],
            "priority": item["priority"],
        }
        for item in recommendations
    ]
