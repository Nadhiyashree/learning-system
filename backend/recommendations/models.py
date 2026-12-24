from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship

from .database import Base


class Course(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String(255), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=False)
    duration = Column(String(100), nullable=False)
    course_link = Column(String(2048), nullable=False)
    difficulty_level = Column(String(50), nullable=False, default="Beginner")

    skill_links = relationship("CourseSkill", back_populates="course", cascade="all, delete-orphan")


class CourseSkill(Base):
    __tablename__ = "course_skills"
    __table_args__ = (UniqueConstraint("course_id", "skill_id", name="uq_course_skill"),)

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.course_id", ondelete="CASCADE"), nullable=False)
    skill_id = Column(Integer, nullable=False, index=True)

    course = relationship("Course", back_populates="skill_links")


class LearningMaterial(Base):
    __tablename__ = "learning_materials"

    material_id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    resource_link = Column(String(2048), nullable=False)
    material_type = Column(String(50), nullable=False)


class LearnerCourseProgress(Base):
    """Progress record owned by this integration, without duplicating Learner entity."""
    __tablename__ = "learner_course_progress"
    __table_args__ = (UniqueConstraint("learner_id", "course_id", name="uq_learner_course"),)

    id = Column(Integer, primary_key=True)
    learner_id = Column(Integer, nullable=False, index=True)
    course_id = Column(Integer, ForeignKey("courses.course_id", ondelete="CASCADE"), nullable=False)
    completed = Column(Boolean, nullable=False, default=False)
