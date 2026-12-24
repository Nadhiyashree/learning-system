from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .assessment import create_assessment
from .database import get_db
from .progress_calculator import calculate_summary
from .report_generator import generate_report
from .schemas import (
    AssessmentCreate,
    AssessmentResponse,
    CourseEnrollmentCreate,
    CourseProgressResponse,
    CourseProgressUpdate,
    FinalReport,
    ProgressSummary,
)
from .service import get_assessment_results, get_course_progress, get_progress
from .tracking import enroll_course, update_course_progress
from .validators import validate_ids

router = APIRouter()


@router.post("/progress/{learner_id}/courses", response_model=CourseProgressResponse, status_code=201)
def record_enrollment(learner_id: int, payload: CourseEnrollmentCreate, db: Session = Depends(get_db)):
    validate_ids(learner_id, payload.course_id)
    return enroll_course(db, learner_id, payload)


@router.get("/progress/{learner_id}", response_model=list[CourseProgressResponse])
def get_learner_progress(learner_id: int, db: Session = Depends(get_db)):
    validate_ids(learner_id)
    return get_progress(db, learner_id)


@router.put("/progress/{learner_id}/courses/{course_id}", response_model=CourseProgressResponse)
def update_progress(learner_id: int, course_id: int, payload: CourseProgressUpdate, db: Session = Depends(get_db)):
    validate_ids(learner_id, course_id)
    progress = get_course_progress(db, learner_id, course_id)
    if not progress:
        raise HTTPException(404, "Course progress not found")
    return update_course_progress(db, progress, payload)


@router.post("/assessments/results", response_model=AssessmentResponse, status_code=201)
def record_assessment(payload: AssessmentCreate, db: Session = Depends(get_db)):
    validate_ids(payload.learner_id, payload.course_id)
    return create_assessment(db, payload)


@router.get("/assessments/{learner_id}", response_model=list[AssessmentResponse])
def get_assessments(learner_id: int, db: Session = Depends(get_db)):
    validate_ids(learner_id)
    return get_assessment_results(db, learner_id)


@router.get("/progress/{learner_id}/summary", response_model=ProgressSummary)
def progress_summary(learner_id: int, db: Session = Depends(get_db)):
    validate_ids(learner_id)
    return calculate_summary(db, learner_id)


@router.get("/reports/{learner_id}", response_model=FinalReport)
def final_report(learner_id: int, db: Session = Depends(get_db)):
    validate_ids(learner_id)
    return generate_report(db, learner_id)
