from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.users import service
from backend.users.schemas import (
    CompletedCourseCreate,
    CompletedCourseResponse,
    LearnerCreate,
    LearnerResponse,
    LearnerSkillResponse,
    LearnerUpdate,
    SkillCreate,
    SkillUpdate,
    TargetRoleCreate,
    TargetRoleResponse,
)
from backend.users.validators import hash_password, normalize_email, validate_name


router = APIRouter(tags=["Learner Profiles"])


def learner_or_404(db: Session, learner_id: int):
    learner = service.get_learner(db, learner_id)
    if learner is None:
        raise HTTPException(status_code=404, detail="Learner not found")
    return learner


@router.post("/learners/register", status_code=status.HTTP_201_CREATED)
def register_learner(payload: LearnerCreate, db: Session = Depends(get_db)):
    try:
        name = validate_name(payload.name)
        email = normalize_email(str(payload.email))
        password_hash = hash_password(payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    if service.get_learner_by_email(db, email) is not None:
        raise HTTPException(status_code=409, detail="Email is already registered")

    learner = service.create_learner(db, name, email, password_hash)
    return LearnerResponse.model_validate(learner)


@router.get("/learners/{learner_id}", response_model=LearnerResponse)
def get_learner(learner_id: int, db: Session = Depends(get_db)):
    return learner_or_404(db, learner_id)


@router.put("/learners/{learner_id}", response_model=LearnerResponse)
def update_learner(
    learner_id: int,
    payload: LearnerUpdate,
    db: Session = Depends(get_db),
):
    learner = learner_or_404(db, learner_id)
    try:
        name = validate_name(payload.name) if payload.name is not None else None
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    email = normalize_email(str(payload.email)) if payload.email is not None else None

    if email is not None:
        existing = service.get_learner_by_email(db, email)
        if existing is not None and existing.learner_id != learner_id:
            raise HTTPException(status_code=409, detail="Email is already registered")

    try:
        return service.update_learner(db, learner, name, email)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email is already registered") from exc


@router.post(
    "/learners/{learner_id}/skills",
    response_model=LearnerSkillResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_skill(
    learner_id: int,
    payload: SkillCreate,
    db: Session = Depends(get_db),
):
    learner_or_404(db, learner_id)
    try:
        record = service.add_learner_skill(
            db,
            learner_id,
            payload.skill_name,
            payload.proficiency_level,
        )
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc

    return LearnerSkillResponse(
        learner_skill_id=record.learner_skill_id,
        skill_id=record.skill_id,
        skill_name=record.skill.skill_name,
        proficiency_level=record.proficiency_level,
    )


@router.get(
    "/learners/{learner_id}/skills",
    response_model=list[LearnerSkillResponse],
)
def list_skills(learner_id: int, db: Session = Depends(get_db)):
    learner_or_404(db, learner_id)
    return service.get_learner_skills(db, learner_id)


@router.put(
    "/learners/{learner_id}/skills/{skill_id}",
    response_model=LearnerSkillResponse,
)
def update_skill(
    learner_id: int,
    skill_id: int,
    payload: SkillUpdate,
    db: Session = Depends(get_db),
):
    learner_or_404(db, learner_id)
    try:
        record = service.update_learner_skill(
            db,
            learner_id,
            skill_id,
            payload.skill_name,
            payload.proficiency_level,
        )
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    if record is None:
        raise HTTPException(status_code=404, detail="Learner skill not found")
    return LearnerSkillResponse(
        learner_skill_id=record.learner_skill_id,
        skill_id=record.skill_id,
        skill_name=record.skill.skill_name,
        proficiency_level=record.proficiency_level,
    )


@router.delete("/learners/{learner_id}/skills/{skill_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_skill(learner_id: int, skill_id: int, db: Session = Depends(get_db)):
    learner_or_404(db, learner_id)
    if not service.delete_learner_skill(db, learner_id, skill_id):
        raise HTTPException(status_code=404, detail="Learner skill not found")
    return None


@router.put("/learners/{learner_id}/target-role", response_model=TargetRoleResponse)
def set_target_role(
    learner_id: int,
    payload: TargetRoleCreate,
    db: Session = Depends(get_db),
):
    learner_or_404(db, learner_id)
    if payload.role_id is None and not payload.role_name:
        raise HTTPException(status_code=422, detail="Provide role_id or role_name")
    try:
        target = service.set_target_role(
            db,
            learner_id,
            payload.role_id,
            payload.role_name,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return TargetRoleResponse(role_id=target.role.role_id, role_name=target.role.role_name)


@router.get("/learners/{learner_id}/target-role", response_model=TargetRoleResponse)
def get_target_role(learner_id: int, db: Session = Depends(get_db)):
    learner_or_404(db, learner_id)
    target = service.get_target_role(db, learner_id)
    if target is None:
        raise HTTPException(status_code=404, detail="Target job role not selected")
    return TargetRoleResponse(role_id=target.role.role_id, role_name=target.role.role_name)


@router.post(
    "/learners/{learner_id}/completed-courses",
    response_model=CompletedCourseResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_completed_course(
    learner_id: int,
    payload: CompletedCourseCreate,
    db: Session = Depends(get_db),
):
    learner_or_404(db, learner_id)
    course = service.add_completed_course(
        db,
        learner_id,
        payload.course_name,
        payload.completion_date,
    )
    return course


@router.get(
    "/learners/{learner_id}/completed-courses",
    response_model=list[CompletedCourseResponse],
)
def list_completed_courses(learner_id: int, db: Session = Depends(get_db)):
    learner_or_404(db, learner_id)
    return service.get_completed_courses(db, learner_id)
