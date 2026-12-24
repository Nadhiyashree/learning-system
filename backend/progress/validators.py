from datetime import date

from fastapi import HTTPException

from .models import VALID_STATUSES


def validate_ids(learner_id: int, course_id: int | None = None) -> None:
    if learner_id < 1:
        raise HTTPException(422, "learner_id must be positive")
    if course_id is not None and course_id < 1:
        raise HTTPException(422, "course_id must be positive")


def validate_status(status: str) -> str:
    if status is not None and status not in VALID_STATUSES:
        raise HTTPException(422, f"status must be one of: {', '.join(sorted(VALID_STATUSES))}")
    return status


def validate_progress(status: str, progress_percentage: float) -> None:
    if status == "Completed" and progress_percentage != 100:
        raise HTTPException(422, "A completed course must have 100% progress")


def validate_assessment(score: float, maximum_marks: float) -> float:
    if maximum_marks <= 0:
        raise HTTPException(422, "maximum_marks must be greater than zero")
    if score < 0:
        raise HTTPException(422, "score cannot be negative")
    if score > maximum_marks:
        raise HTTPException(422, "score cannot exceed maximum_marks")
    return round((score / maximum_marks) * 100, 2)
