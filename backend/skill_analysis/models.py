from sqlalchemy import Column, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import relationship

from .database import Base


class JobRole(Base):
    __tablename__ = "job_roles"

    role_id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String(100), nullable=False, unique=True, index=True)
    description = Column(String(500), nullable=True)
    required_skills = relationship(
        "RoleRequiredSkill",
        back_populates="role",
        cascade="all, delete-orphan",
    )


class RoleRequiredSkill(Base):
    __tablename__ = "role_required_skills"
    __table_args__ = (
        UniqueConstraint("role_id", "skill_name", name="uq_role_required_skill"),
    )

    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey("job_roles.role_id", ondelete="CASCADE"), nullable=False)
    # This module intentionally stores names as a string until Member 2 exposes a shared Skill contract.
    skill_name = Column(String(150), nullable=False, index=True)
    importance_level = Column(String(20), nullable=False, default="medium")
    role = relationship("JobRole", back_populates="required_skills")

