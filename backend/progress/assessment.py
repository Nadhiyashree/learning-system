from sqlalchemy.orm import Session

from .models import AssessmentResult
from .schemas import AssessmentCreate
from .validators import validate_assessment


def create_assessment(db: Session, payload: AssessmentCreate) -> AssessmentResult:
    percentage = validate_assessment(payload.score, payload.maximum_marks)
    assessment = AssessmentResult(
        learner_id=payload.learner_id,
        course_id=payload.course_id,
        score=payload.score,
        maximum_marks=payload.maximum_marks,
        percentage=percentage,
        assessment_date=payload.assessment_date,
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    return assessment
