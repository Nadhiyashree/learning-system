from datetime import date, datetime
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, EmailStr, Field


T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str
    data: T


class LearnerCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class LearnerUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    email: EmailStr | None = None


class LearnerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    learner_id: int
    name: str
    email: str
    created_at: datetime


class SkillCreate(BaseModel):
    skill_name: str = Field(min_length=1, max_length=255)
    proficiency_level: str = Field(min_length=1, max_length=50)


class SkillUpdate(BaseModel):
    skill_name: str | None = Field(default=None, min_length=1, max_length=255)
    proficiency_level: str | None = Field(default=None, min_length=1, max_length=50)


class LearnerSkillResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    learner_skill_id: int
    skill_id: int
    skill_name: str
    proficiency_level: str


class TargetRoleCreate(BaseModel):
    role_name: str | None = Field(default=None, min_length=1, max_length=255)
    role_id: int | None = None


class TargetRoleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    role_id: int
    role_name: str


class CompletedCourseCreate(BaseModel):
    course_name: str = Field(min_length=1, max_length=255)
    completion_date: date


class CompletedCourseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    completed_course_id: int
    course_name: str
    completion_date: date
