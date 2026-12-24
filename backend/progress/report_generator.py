import os

import httpx
from sqlalchemy.orm import Session

from .progress_calculator import calculate_summary
from .service import get_assessment_results, get_progress


def fetch_integration(base_url_env: str, path: str) -> dict | list:
    base_url = os.getenv(base_url_env)
    if not base_url:
        return {}
    try:
        response = httpx.get(f"{base_url.rstrip('/')}{path}", timeout=5.0)
        response.raise_for_status()
        return response.json()
    except (httpx.HTTPError, ValueError):
        return {}


def generate_report(db: Session, learner_id: int) -> dict:
    summary = calculate_summary(db, learner_id)
    progress_rows = get_progress(db, learner_id)
    assessments = get_assessment_results(db, learner_id)

    profile = fetch_integration("LEARNER_PROFILE_API_URL", f"/learners/{learner_id}")
    gap = fetch_integration("SKILL_GAP_API_URL", f"/skill-gap/{learner_id}")
    recommendations = fetch_integration("RECOMMENDATIONS_API_URL", f"/recommendations/{learner_id}")

    if isinstance(profile, dict):
        learner_name = profile.get("name")
        target_role = profile.get("target_role") or profile.get("targetRole")
        current_skills = profile.get("current_skills") or profile.get("skills") or []
    else:
        learner_name = target_role = None
        current_skills = []

    if isinstance(gap, dict):
        missing_skills = gap.get("missing_skills") or gap.get("missingSkills") or []
    else:
        missing_skills = []

    if isinstance(recommendations, dict):
        recommended_courses = recommendations.get("recommendations") or recommendations.get("learning_path") or []
    elif isinstance(recommendations, list):
        recommended_courses = recommendations
    else:
        recommended_courses = []

    completed = [row.course_id for row in progress_rows if row.status == "Completed" or row.progress_percentage == 100]
    in_progress = [row.course_id for row in progress_rows if row.status == "In Progress"]
    pending = [row.course_id for row in progress_rows if row.status == "Not Started"]
    if summary["completion_percentage"] >= 100:
        learning_status = "Completed"
    elif summary["completed_courses"] or summary["in_progress_courses"]:
        learning_status = "In Progress"
    else:
        learning_status = "Not Started"

    return {
        "learner_id": learner_id,
        "learner_name": learner_name,
        "target_role": target_role,
        "current_skills": current_skills,
        "missing_skills": missing_skills,
        "recommended_courses": recommended_courses,
        "completed_course_ids": completed,
        "in_progress_course_ids": in_progress,
        "pending_course_ids": pending,
        "assessment_scores": [
            {
                "assessment_id": item.assessment_id,
                "course_id": item.course_id,
                "score": item.score,
                "maximum_marks": item.maximum_marks,
                "percentage": item.percentage,
                "assessment_date": item.assessment_date,
            }
            for item in assessments
        ],
        **summary,
        "learning_status": learning_status,
    }
