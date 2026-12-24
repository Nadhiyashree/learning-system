from datetime import date

from fastapi import HTTPException
from sqlalchemy.orm import Session

from .models import CourseProgress
from .schemas import CourseEnrollmentCreate, CourseProgressUpdate
from .service import get_course_progress
from .validators import validate_progress, validate_status


def enroll_course(db: Session, learner_id: int, payload: CourseEnrollmentCreate) -> CourseProgress:
    status = validate_status(payload.status)
    validate_progress(status, payload.progress_percentage)
    existing = get_course_progress(db, learner_id, payload.course_id)
    if existing:
        raise HTTPException(409, "Learner is already enrolled in this course")
    progress = CourseProgress(
        learner_id=learner_id,
        course_id=payload.course_id,
        status=status,
        progress_percentage=100.0 if status == "Completed" else payload.progress_percentage,
        start_date=payload.start_date,
        completion_date=payload.completion_date,
    )
    if status == "Completed" and progress.completion_date is None:
        progress.completion_date = date.today()
    db.add(progress)
    db.commit()
    db.refresh(progress)
    return progress


def update_course_progress(db: Session, progress: CourseProgress, payload: CourseProgressUpdate) -> CourseProgress:
    updates = payload.model_dump(exclude_unset=True)
    if updates.get("status") is None:
        updates.pop("status", None)
    status = updates.get("status", progress.status)
    percentage = updates.get("progress_percentage", progress.progress_percentage)
    validate_status(status)
    validate_progress(status, percentage)

    if status == "Completed":
        percentage = 100.0
        if updates.get("completion_date") is None:
            updates["completion_date"] = progress.completion_date or date.today()
    elif status == "In Progress" and updates.get("start_date") is None:
        updates["start_date"] = progress.start_date or date.today()
    for field, value in updates.items():
        setattr(progress, field, value)
    progress.status = status
    progress.progress_percentage = percentage
    db.commit()
    db.refresh(progress)
    return progress
