from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class CourseEnrollmentCreate(BaseModel):
    course_id: int = Field(gt=0)
    status: str = "Not Started"
    progress_percentage: float = Field(default=0.0, ge=0, le=100)
    start_date: Optional[date] = None
    completion_date: Optional[date] = None


class CourseProgressUpdate(BaseModel):
    status: Optional[str] = None
    progress_percentage: Optional[float] = Field(default=None, ge=0, le=100)
    start_date: Optional[date] = None
    completion_date: Optional[date] = None


class CourseProgressResponse(BaseModel):
    progress_id: int
    learner_id: int
    course_id: int
    status: str
    progress_percentage: float
    start_date: Optional[date]
    completion_date: Optional[date]

    model_config = {"from_attributes": True}


class AssessmentCreate(BaseModel):
    learner_id: int = Field(gt=0)
    course_id: int = Field(gt=0)
    score: float = Field(ge=0)
    maximum_marks: float = Field(gt=0)
    assessment_date: date


class AssessmentResponse(BaseModel):
    assessment_id: int
    learner_id: int
    course_id: int
    score: float
    maximum_marks: float
    percentage: float
    assessment_date: date

    model_config = {"from_attributes": True}


class ProgressSummary(BaseModel):
    learner_id: int
    total_courses: int
    completed_courses: int
    in_progress_courses: int
    pending_courses: int
    completion_percentage: float
    average_assessment_score: float


class FinalReport(BaseModel):
    learner_id: int
    learner_name: Optional[str] = None
    target_role: Optional[str] = None
    current_skills: list[str] = []
    missing_skills: list[str] = []
    recommended_courses: list[dict] = []
    completed_course_ids: list[int] = []
    in_progress_course_ids: list[int] = []
    pending_course_ids: list[int] = []
    assessment_scores: list[dict] = []
    total_courses: int
    completed_courses: int
    in_progress_courses: int
    pending_courses: int
    completion_percentage: float
    average_assessment_score: float
    learning_status: str
