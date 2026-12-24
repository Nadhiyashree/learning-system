from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import AssessmentResult, CourseProgress


def get_progress(db: Session, learner_id: int) -> list[CourseProgress]:
    return list(db.scalars(select(CourseProgress).where(CourseProgress.learner_id == learner_id).order_by(CourseProgress.progress_id)))


def get_course_progress(db: Session, learner_id: int, course_id: int) -> CourseProgress | None:
    return db.scalar(select(CourseProgress).where(CourseProgress.learner_id == learner_id, CourseProgress.course_id == course_id))


def get_assessment_results(db: Session, learner_id: int) -> list[AssessmentResult]:
    return list(db.scalars(select(AssessmentResult).where(AssessmentResult.learner_id == learner_id).order_by(AssessmentResult.assessment_id)))
