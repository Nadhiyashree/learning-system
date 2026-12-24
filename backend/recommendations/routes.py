from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from .course_manager import (
    course_skill_ids,
    create_course,
    delete_course,
    map_course_skills,
    update_course,
)
from .database import get_db
from .learning_path import build_learning_path
from .models import LearningMaterial
from .recommendation_engine import build_recommendations
from .schemas import (
    CourseCreate,
    CourseResponse,
    CourseUpdate,
    LearningMaterialCreate,
    LearningMaterialResponse,
    LearningPathResponse,
    RecommendationResponse,
    SkillMappingRequest,
    SkillMappingResponse,
)
from .service import get_course, get_materials, get_skill_course_ids, list_courses
from .validators import validate_positive_id, validate_url

router = APIRouter()


def course_response(db: Session, course) -> CourseResponse:
    return CourseResponse.model_validate({
        **{column.name: getattr(course, column.name) for column in course.__table__.columns},
        "skill_ids": course_skill_ids(db, course.course_id),
    })


@router.post("/courses", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def add_course(payload: CourseCreate, db: Session = Depends(get_db)):
    return course_response(db, create_course(db, payload))


@router.get("/courses", response_model=List[CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return [course_response(db, course) for course in list_courses(db)]


@router.get("/courses/{course_id}", response_model=CourseResponse)
def get_one_course(course_id: int, db: Session = Depends(get_db)):
    validate_positive_id(course_id, "course_id")
    course = get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course_response(db, course)


@router.put("/courses/{course_id}", response_model=CourseResponse)
def put_course(course_id: int, payload: CourseUpdate, db: Session = Depends(get_db)):
    validate_positive_id(course_id, "course_id")
    course = get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course_response(db, update_course(db, course, payload))


@router.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_course(course_id: int, db: Session = Depends(get_db)):
    validate_positive_id(course_id, "course_id")
    course = get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    delete_course(db, course)


@router.post("/courses/{course_id}/skills", response_model=SkillMappingResponse)
def map_skills(course_id: int, payload: SkillMappingRequest, db: Session = Depends(get_db)):
    validate_positive_id(course_id, "course_id")
    if not get_course(db, course_id):
        raise HTTPException(status_code=404, detail="Course not found")
    mapped, duplicates = map_course_skills(db, course_id, payload.skill_ids)
    all_ids = course_skill_ids(db, course_id)
    return SkillMappingResponse(course_id=course_id, mapped_skill_ids=mapped, duplicate_skill_ids=duplicates)


@router.get("/skills/{skill_id}/courses", response_model=List[CourseResponse])
def courses_for_skill(skill_id: int, db: Session = Depends(get_db)):
    validate_positive_id(skill_id, "skill_id")
    return [course_response(db, get_course(db, course_id)) for course_id in get_skill_course_ids(db, skill_id)]


@router.post("/learning-materials", response_model=LearningMaterialResponse, status_code=status.HTTP_201_CREATED)
def add_learning_material(payload: LearningMaterialCreate, db: Session = Depends(get_db)):
    validate_positive_id(payload.skill_id, "skill_id")
    material = LearningMaterial(
        skill_id=payload.skill_id,
        title=payload.title,
        description=payload.description,
        resource_link=validate_url(payload.resource_link, "resource_link"),
        material_type=payload.material_type,
    )
    db.add(material)
    db.commit()
    db.refresh(material)
    return material


@router.get("/skills/{skill_id}/learning-materials", response_model=List[LearningMaterialResponse])
def learning_materials_for_skill(skill_id: int, db: Session = Depends(get_db)):
    validate_positive_id(skill_id, "skill_id")
    return get_materials(db, skill_id)


@router.get("/recommendations/{learner_id}", response_model=RecommendationResponse)
def recommendations(
    learner_id: int,
    missing_skills: List[str] = Query(..., description="Missing skill names, or ID:name pairs (for example 1:Statistics)"),
    skill_ids: Optional[List[int]] = Query(None, description="Skill IDs aligned with missing_skills"),
    target_role: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    validate_positive_id(learner_id, "learner_id")
    items = build_recommendations(db, learner_id, missing_skills, skill_ids)
    message = None if items else "No suitable courses are available for the missing skills."
    return RecommendationResponse(
        learner_id=learner_id,
        target_role=target_role,
        recommendations=items,
        message=message,
    )


@router.get("/learning-path/{learner_id}", response_model=LearningPathResponse)
def learning_path(
    learner_id: int,
    missing_skills: List[str] = Query(...),
    skill_ids: Optional[List[int]] = Query(None),
    target_role: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    validate_positive_id(learner_id, "learner_id")
    items = build_learning_path(db, learner_id, missing_skills, skill_ids)
    message = None if items else "No learning path could be generated for the missing skills."
    return LearningPathResponse(
        learner_id=learner_id,
        target_role=target_role,
        learning_path=items,
        message=message,
    )
