import re
from typing import Iterable, Optional

from sqlalchemy.orm import Session

from .models import Course
from .service import get_completed_course_ids, get_skill_course_ids


KNOWN_SKILL_IDS = {"Statistics": 1, "Power BI": 2, "Data Visualization": 3}


def resolve_missing_skills(
    missing_skills: list[str],
    skill_ids: Optional[list[int]] = None,
) -> list[tuple[str, int]]:
    resolved = []
    for index, raw_name in enumerate(missing_skills):
        name = raw_name.strip()
        skill_id = None
        if ":" in name:
            left, right = name.split(":", 1)
            if left.strip().isdigit():
                skill_id = int(left.strip())
                name = right.strip()
        if skill_id is None and skill_ids and index < len(skill_ids):
            skill_id = skill_ids[index]
        if skill_id is None:
            skill_id = KNOWN_SKILL_IDS.get(name)
        if skill_id is None:
            continue
        resolved.append((name, skill_id))
    return list(dict.fromkeys(resolved))


def build_recommendations(
    db: Session,
    learner_id: int,
    missing_skills: list[str],
    skill_ids: Optional[list[int]] = None,
) -> list[dict]:
    resolved = resolve_missing_skills(missing_skills, skill_ids)
    completed_ids = get_completed_course_ids(db, learner_id)
    seen_course_ids = set()
    recommendations = []

    for priority, (skill_name, skill_id) in enumerate(resolved, start=1):
        course_ids = get_skill_course_ids(db, skill_id)
        for course_id in course_ids:
            if course_id in completed_ids or course_id in seen_course_ids:
                continue
            course = db.get(Course, course_id)
            if course:
                seen_course_ids.add(course_id)
                recommendations.append({
                    "skill": skill_name,
                    "skill_id": skill_id,
                    "course_id": course.course_id,
                    "course": course.course_name,
                    "course_description": course.description,
                    "duration": course.duration,
                    "learning_resource_link": course.course_link,
                    "priority": priority,
                })
                break

    return recommendations
