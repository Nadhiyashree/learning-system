from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from .models import Course, CourseSkill
from .schemas import CourseCreate, CourseUpdate
from .validators import validate_skill_ids, validate_url


def course_skill_ids(db: Session, course_id: int) -> list[int]:
    return list(dict.fromkeys(
        skill_id for (skill_id,) in db.query(CourseSkill.skill_id)
        .filter(CourseSkill.course_id == course_id)
        .order_by(CourseSkill.id)
    ))


def create_course(db: Session, payload: CourseCreate) -> Course:
    if db.query(Course).filter(Course.course_name == payload.course_name).first():
        raise HTTPException(status_code=409, detail="A course with this name already exists")
    course_link = validate_url(payload.course_link, "course_link")
    course = Course(
        course_name=payload.course_name,
        description=payload.description,
        duration=payload.duration,
        course_link=course_link,
        difficulty_level=payload.difficulty_level,
    )
    db.add(course)
    db.flush()
    for skill_id in validate_skill_ids(payload.skill_ids):
        db.add(CourseSkill(course_id=course.course_id, skill_id=skill_id))
    db.commit()
    db.refresh(course)
    return course


def update_course(db: Session, course: Course, payload: CourseUpdate) -> Course:
    updates = payload.model_dump(exclude_unset=True)
    if "course_name" in updates:
        duplicate = db.query(Course).filter(
            Course.course_name == updates["course_name"],
            Course.course_id != course.course_id,
        ).first()
        if duplicate:
            raise HTTPException(status_code=409, detail="A course with this name already exists")
    if "course_link" in updates:
        updates["course_link"] = validate_url(updates["course_link"], "course_link")
    for field, value in updates.items():
        setattr(course, field, value)
    db.commit()
    db.refresh(course)
    return course


def delete_course(db: Session, course: Course) -> None:
    db.delete(course)
    db.commit()


def map_course_skills(db: Session, course_id: int, skill_ids: list[int]) -> tuple[list[int], list[int]]:
    ids = validate_skill_ids(skill_ids)
    mapped = []
    duplicates = []
    for skill_id in ids:
        existing = db.query(CourseSkill).filter_by(course_id=course_id, skill_id=skill_id).first()
        if existing:
            duplicates.append(skill_id)
            continue
        db.add(CourseSkill(course_id=course_id, skill_id=skill_id))
        mapped.append(skill_id)
    db.commit()
    return mapped, duplicates
