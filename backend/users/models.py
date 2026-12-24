from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class Learner(Base):
    __tablename__ = "learner"

    learner_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    skills: Mapped[list["LearnerSkill"]] = relationship(
        back_populates="learner",
        cascade="all, delete-orphan",
    )
    target_role: Mapped["LearnerTargetRole | None"] = relationship(
        back_populates="learner",
        cascade="all, delete-orphan",
        uselist=False,
    )
    completed_courses: Mapped[list["CompletedCourse"]] = relationship(
        back_populates="learner",
        cascade="all, delete-orphan",
    )


class Skill(Base):
    __tablename__ = "skill"

    skill_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    skill_name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    learner_skills: Mapped[list["LearnerSkill"]] = relationship(back_populates="skill")


class LearnerSkill(Base):
    __tablename__ = "learner_skill"
    __table_args__ = (
        UniqueConstraint("learner_id", "skill_id", name="uq_learner_skill"),
    )

    learner_skill_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    learner_id: Mapped[int] = mapped_column(
        ForeignKey("learner.learner_id", ondelete="CASCADE"),
        nullable=False,
    )
    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skill.skill_id", ondelete="CASCADE"),
        nullable=False,
    )
    proficiency_level: Mapped[str] = mapped_column(String(50), nullable=False)

    learner: Mapped["Learner"] = relationship(back_populates="skills")
    skill: Mapped["Skill"] = relationship(back_populates="learner_skills")


class JobRole(Base):
    __tablename__ = "job_role"

    role_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    role_name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    learner_targets: Mapped[list["LearnerTargetRole"]] = relationship(back_populates="role")


class LearnerTargetRole(Base):
    __tablename__ = "learner_target_role"
    __table_args__ = (
        UniqueConstraint("learner_id", name="uq_learner_target_role"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    learner_id: Mapped[int] = mapped_column(
        ForeignKey("learner.learner_id", ondelete="CASCADE"),
        nullable=False,
    )
    role_id: Mapped[int] = mapped_column(
        ForeignKey("job_role.role_id", ondelete="CASCADE"),
        nullable=False,
    )

    learner: Mapped["Learner"] = relationship(back_populates="target_role")
    role: Mapped["JobRole"] = relationship(back_populates="learner_targets")


class CompletedCourse(Base):
    __tablename__ = "completed_course"

    completed_course_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    learner_id: Mapped[int] = mapped_column(
        ForeignKey("learner.learner_id", ondelete="CASCADE"),
        nullable=False,
    )
    course_name: Mapped[str] = mapped_column(String(255), nullable=False)
    completion_date: Mapped[date] = mapped_column(Date, nullable=False)

    learner: Mapped["Learner"] = relationship(back_populates="completed_courses")
