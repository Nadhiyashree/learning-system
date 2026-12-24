from typing import List, Optional

from pydantic import BaseModel, Field, HttpUrl


class CourseBase(BaseModel):
    course_name: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    duration: str = Field(min_length=1, max_length=100)
    course_link: str
    difficulty_level: str = Field(default="Beginner", max_length=50)


class CourseCreate(CourseBase):
    skill_ids: List[int] = Field(default_factory=list)


class CourseUpdate(BaseModel):
    course_name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, min_length=1)
    duration: Optional[str] = Field(default=None, min_length=1, max_length=100)
    course_link: Optional[str] = None
    difficulty_level: Optional[str] = Field(default=None, max_length=50)


class CourseResponse(CourseBase):
    course_id: int
    skill_ids: List[int] = Field(default_factory=list)

    model_config = {"from_attributes": True}


class SkillMappingRequest(BaseModel):
    skill_ids: List[int] = Field(min_length=1)


class SkillMappingResponse(BaseModel):
    course_id: int
    mapped_skill_ids: List[int]
    duplicate_skill_ids: List[int] = Field(default_factory=list)


class LearningMaterialCreate(BaseModel):
    skill_id: int
    title: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    resource_link: str
    material_type: str = Field(default="article", max_length=50)


class LearningMaterialResponse(LearningMaterialCreate):
    material_id: int

    model_config = {"from_attributes": True}


class RecommendationItem(BaseModel):
    skill: str
    course: str
    duration: str
    priority: int
    course_id: Optional[int] = None
    course_description: Optional[str] = None
    learning_resource_link: Optional[str] = None


class RecommendationResponse(BaseModel):
    learner_id: int
    target_role: Optional[str] = None
    recommendations: List[RecommendationItem]
    message: Optional[str] = None


class LearningPathItem(RecommendationItem):
    skill_id: Optional[int] = None


class LearningPathResponse(BaseModel):
    learner_id: int
    target_role: Optional[str] = None
    learning_path: List[LearningPathItem]
    message: Optional[str] = None
