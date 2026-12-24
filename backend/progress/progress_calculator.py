from sqlalchemy.orm import Session

from .models import AssessmentResult, CourseProgress
from .service import get_assessment_results, get_progress


def calculate_summary(db: Session, learner_id: int) -> dict:
    progress_rows = get_progress(db, learner_id)
    assessments = get_assessment_results(db, learner_id)
    total = len(progress_rows)
    completed = sum(row.status == "Completed" or row.progress_percentage == 100 for row in progress_rows)
    in_progress = sum(row.status == "In Progress" for row in progress_rows)
    pending = sum(row.status == "Not Started" for row in progress_rows)
    completion = round((completed / total) * 100, 2) if total else 0.0
    average = round(sum(item.percentage for item in assessments) / len(assessments), 2) if assessments else 0.0
    return {
        "learner_id": learner_id,
        "total_courses": total,
        "completed_courses": completed,
        "in_progress_courses": in_progress,
        "pending_courses": pending,
        "completion_percentage": completion,
        "average_assessment_score": average,
    }
