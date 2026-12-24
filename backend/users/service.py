from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.users.models import (
    CompletedCourse,
    JobRole,
    Learner,
    LearnerSkill,
    LearnerTargetRole,
    Skill,
)


def get_learner(db: Session, learner_id: int) -> Learner | None:
    return db.get(Learner, learner_id)


def get_learner_by_email(db: Session, email: str) -> Learner | None:
    return db.scalar(select(Learner).where(Learner.email == email))


def create_learner(db: Session, name: str, email: str, password_hash: str) -> Learner:
    learner = Learner(name=name, email=email, password_hash=password_hash)
    db.add(learner)
    db.commit()
    db.refresh(learner)
    return learner


def update_learner(db: Session, learner: Learner, name: str | None, email: str | None) -> Learner:
    if name is not None:
        learner.name = name
    if email is not None:
        learner.email = email
    db.commit()
    db.refresh(learner)
    return learner


def get_or_create_skill(db: Session, skill_name: str) -> Skill:
    normalized_name = skill_name.strip()
    skill = db.scalar(select(Skill).where(Skill.skill_name == normalized_name))
    if skill is None:
        skill = Skill(skill_name=normalized_name)
        db.add(skill)
        db.flush()
    return skill


def get_learner_skills(db: Session, learner_id: int) -> list[dict]:
    records = db.scalars(
        select(LearnerSkill)
        .join(Skill, LearnerSkill.skill_id == Skill.skill_id)
        .where(LearnerSkill.learner_id == learner_id)
        .order_by(Skill.skill_name)
    ).all()
    return [
        {
            "learner_skill_id": record.learner_skill_id,
            "skill_id": record.skill_id,
            "skill_name": record.skill.skill_name,
            "proficiency_level": record.proficiency_level,
        }
        for record in records
    ]


def add_learner_skill(
    db: Session,
    learner_id: int,
    skill_name: str,
    proficiency_level: str,
) -> LearnerSkill:
    skill = get_or_create_skill(db, skill_name)
    existing = db.scalar(
        select(LearnerSkill).where(
            LearnerSkill.learner_id == learner_id,
            LearnerSkill.skill_id == skill.skill_id,
        )
    )
    if existing is not None:
        raise ValueError("Learner already has this skill")

    record = LearnerSkill(
        learner_id=learner_id,
        skill_id=skill.skill_id,
        proficiency_level=proficiency_level.strip(),
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def update_learner_skill(
    db: Session,
    learner_id: int,
    skill_id: int,
    skill_name: str | None,
    proficiency_level: str | None,
) -> LearnerSkill | None:
    record = db.scalar(
        select(LearnerSkill).where(
            LearnerSkill.learner_id == learner_id,
            LearnerSkill.skill_id == skill_id,
        )
    )
    if record is None:
        return None

    if skill_name is not None:
        skill = get_or_create_skill(db, skill_name)
        duplicate = db.scalar(
            select(LearnerSkill).where(
                LearnerSkill.learner_id == learner_id,
                LearnerSkill.skill_id == skill.skill_id,
                LearnerSkill.learner_skill_id != record.learner_skill_id,
            )
        )
        if duplicate is not None:
            raise ValueError("Learner already has this skill")
        record.skill_id = skill.skill_id
    if proficiency_level is not None:
        record.proficiency_level = proficiency_level.strip()

    db.commit()
    db.refresh(record)
    return record


def delete_learner_skill(db: Session, learner_id: int, skill_id: int) -> bool:
    record = db.scalar(
        select(LearnerSkill).where(
            LearnerSkill.learner_id == learner_id,
            LearnerSkill.skill_id == skill_id,
        )
    )
    if record is None:
        return False
    db.delete(record)
    db.commit()
    return True


def set_target_role(
    db: Session,
    learner_id: int,
    role_id: int | None,
    role_name: str | None,
) -> LearnerTargetRole:
    role = db.get(JobRole, role_id) if role_id is not None else None
    if role is None and role_name is not None:
        normalized_name = role_name.strip()
        role = db.scalar(select(JobRole).where(JobRole.role_name == normalized_name))
        if role is None:
            role = JobRole(role_name=normalized_name)
            db.add(role)
            db.flush()
    if role is None:
        raise ValueError("Target job role must exist")

    target = db.scalar(
        select(LearnerTargetRole).where(LearnerTargetRole.learner_id == learner_id)
    )
    if target is None:
        target = LearnerTargetRole(learner_id=learner_id, role_id=role.role_id)
        db.add(target)
    else:
        target.role_id = role.role_id
    db.commit()
    db.refresh(target)
    return target


def get_target_role(db: Session, learner_id: int) -> LearnerTargetRole | None:
    return db.scalar(
        select(LearnerTargetRole).where(LearnerTargetRole.learner_id == learner_id)
    )


def add_completed_course(
    db: Session,
    learner_id: int,
    course_name: str,
    completion_date,
) -> CompletedCourse:
    course = CompletedCourse(
        learner_id=learner_id,
        course_name=course_name.strip(),
        completion_date=completion_date,
    )
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


def get_completed_courses(db: Session, learner_id: int) -> list[CompletedCourse]:
    return list(
        db.scalars(
            select(CompletedCourse)
            .where(CompletedCourse.learner_id == learner_id)
            .order_by(CompletedCourse.completion_date.desc())
        ).all()
    )
