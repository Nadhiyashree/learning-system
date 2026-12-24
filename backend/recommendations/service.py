from typing import Iterable, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Course, CourseSkill, LearningMaterial, LearnerCourseProgress


def get_course(db: Session, course_id: int) -> Optional[Course]:
    return db.get(Course, course_id)


def list_courses(db: Session) -> list[Course]:
    return list(db.scalars(select(Course).order_by(Course.course_id)))


def get_skill_course_ids(db: Session, skill_id: int) -> list[int]:
    rows = db.scalars(
        select(CourseSkill.course_id).where(CourseSkill.skill_id == skill_id)
    )
    return list(dict.fromkeys(rows))


def get_completed_course_ids(db: Session, learner_id: int) -> set[int]:
    rows = db.scalars(
        select(LearnerCourseProgress.course_id).where(
            LearnerCourseProgress.learner_id == learner_id,
            LearnerCourseProgress.completed.is_(True),
        )
    )
    return set(rows)


def get_materials(db: Session, skill_id: int) -> list[LearningMaterial]:
    return list(db.scalars(
        select(LearningMaterial)
        .where(LearningMaterial.skill_id == skill_id)
        .order_by(LearningMaterial.material_id)
    ))
