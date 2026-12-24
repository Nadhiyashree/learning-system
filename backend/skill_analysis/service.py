from collections.abc import Callable
from typing import Any

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .gap_analyzer import analyze_skill_gap
from .models import JobRole, RoleRequiredSkill
from .schemas import (
    LearnerProfileInput,
    RequiredSkillCreate,
    RequiredSkillResponse,
    RoleCreate,
    RoleResponse,
    RoleUpdate,
    SkillGapAnalysisResponse,
)
from .validators import normalize_case, normalize_name


LearnerProfileProvider = Callable[[int], LearnerProfileInput | dict[str, Any] | None]


class SkillGapService:
    def __init__(self, db: Session, learner_profile_provider: LearnerProfileProvider | None = None):
        self.db = db
        self.learner_profile_provider = learner_profile_provider

    def create_role(self, payload: RoleCreate) -> JobRole:
        role = JobRole(role_name=normalize_name(payload.role_name), description=payload.description)
        self.db.add(role)
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ValueError("A job role with this name already exists.") from exc
        self.db.refresh(role)
        return role

    def list_roles(self) -> list[JobRole]:
        return list(self.db.scalars(select(JobRole).order_by(JobRole.role_name)).all())

    def get_role(self, role_id: int) -> JobRole | None:
        return self.db.get(JobRole, role_id)

    def update_role(self, role_id: int, payload: RoleUpdate) -> JobRole | None:
        role = self.get_role(role_id)
        if role is None:
            return None
        if payload.role_name is not None:
            role.role_name = normalize_name(payload.role_name)
        if payload.description is not None:
            role.description = payload.description
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ValueError("A job role with this name already exists.") from exc
        self.db.refresh(role)
        return role

    def add_required_skill(self, role_id: int, payload: RequiredSkillCreate) -> RoleRequiredSkill:
        skill_name = normalize_name(payload.skill_name)
        role = self.get_role(role_id)
        if role is None:
            raise LookupError("Job role")

        for row in self.db.scalars(
            select(RoleRequiredSkill).where(RoleRequiredSkill.role_id == role_id)
        ):
            if normalize_case(row.skill_name) == normalize_case(skill_name):
                raise ValueError("This skill is already required for the job role.")

        row = RoleRequiredSkill(
            role_id=role_id,
            skill_name=skill_name,
            importance_level=payload.importance_level,
        )
        self.db.add(row)
        self.db.commit()
        self.db.refresh(row)
        return row

    def list_required_skills(self, role_id: int) -> list[RoleRequiredSkill] | None:
        if self.get_role(role_id) is None:
            return None
        return list(
            self.db.scalars(
                select(RoleRequiredSkill)
                .where(RoleRequiredSkill.role_id == role_id)
                .order_by(RoleRequiredSkill.skill_name)
            ).all()
        )

    def analyze(self, learner_id: int) -> SkillGapAnalysisResponse:
        if self.learner_profile_provider is None:
            raise ConnectionError("Learner profile provider is not configured.")

        profile = self.learner_profile_provider(learner_id)
        if profile is None:
            raise LookupError("Learner")

        if isinstance(profile, dict):
            profile = LearnerProfileInput.model_validate(profile)

        role_name = normalize_name(profile.target_role)
        role = self.db.scalar(select(JobRole).where(JobRole.role_name.ilike(role_name)))
        if role is None:
            raise LookupError("Target role")

        required_rows = list(
            self.db.scalars(
                select(RoleRequiredSkill)
                .where(RoleRequiredSkill.role_id == role.role_id)
                .order_by(RoleRequiredSkill.id)
            ).all()
        )
        required = [row.skill_name for row in required_rows]
        matching, missing, coverage, gap = analyze_skill_gap(required, profile.skills)

        return SkillGapAnalysisResponse(
            learner_id=learner_id,
            target_role=role.role_name,
            total_required_skills=len(set(normalize_case(skill) for skill in required)),
            matching_skills=matching,
            missing_skills=missing,
            coverage_percentage=coverage,
            gap_percentage=gap,
        )
