from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from .database import get_db
from .schemas import (
    RequiredSkillCreate,
    RequiredSkillResponse,
    RoleCreate,
    RoleResponse,
    RoleUpdate,
)
from .service import SkillGapService


router = APIRouter(tags=["skill-gap-analysis"])


def get_service(request: Request, db: Session = Depends(get_db)) -> SkillGapService:
    provider = getattr(request.app.state, "learner_profile_provider", None)
    return SkillGapService(db, provider)


@router.post("/roles", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role(payload: RoleCreate, db: Session = Depends(get_db)):
    try:
        return SkillGapService(db).create_role(payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc


@router.get("/roles", response_model=list[RoleResponse])
def list_roles(db: Session = Depends(get_db)):
    return SkillGapService(db).list_roles()


@router.get("/roles/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    role = SkillGapService(db).get_role(role_id)
    if role is None:
        raise HTTPException(status_code=404, detail="Job role not found.")
    return role


@router.put("/roles/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, payload: RoleUpdate, db: Session = Depends(get_db)):
    try:
        role = SkillGapService(db).update_role(role_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    if role is None:
        raise HTTPException(status_code=404, detail="Job role not found.")
    return role


@router.post(
    "/roles/{role_id}/required-skills",
    response_model=RequiredSkillResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_required_skill(
    role_id: int,
    payload: RequiredSkillCreate,
    db: Session = Depends(get_db),
):
    try:
        return SkillGapService(db).add_required_skill(role_id, payload)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail="Job role not found.") from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc


@router.get("/roles/{role_id}/required-skills", response_model=list[RequiredSkillResponse])
def list_required_skills(role_id: int, db: Session = Depends(get_db)):
    skills = SkillGapService(db).list_required_skills(role_id)
    if skills is None:
        raise HTTPException(status_code=404, detail="Job role not found.")
    return skills


@router.get("/skill-analysis/{learner_id}")
def analyze_learner(learner_id: int, service: SkillGapService = Depends(get_service)):
    try:
        return service.analyze(learner_id)
    except LookupError as exc:
        name = str(exc)
        if name == "Learner":
            raise HTTPException(status_code=404, detail="Learner not found.") from exc
        raise HTTPException(status_code=404, detail="Learner target role or required skills not found.") from exc
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
