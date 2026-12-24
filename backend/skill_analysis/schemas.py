from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class RoleCreate(BaseModel):
    role_name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)


class RoleUpdate(BaseModel):
    role_name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)


class RoleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    role_id: int
    role_name: str
    description: str | None = None


class RequiredSkillCreate(BaseModel):
    skill_name: str = Field(min_length=1, max_length=150)
    importance_level: Literal["low", "medium", "high"] = "medium"


class RequiredSkillResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role_id: int
    skill_name: str
    importance_level: str


class LearnerProfileInput(BaseModel):
    learner_id: int
    target_role: str
    skills: list[str]


class SkillGapAnalysisResponse(BaseModel):
    learner_id: int
    target_role: str
    total_required_skills: int
    matching_skills: list[str]
    missing_skills: list[str]
    coverage_percentage: float
    gap_percentage: float

