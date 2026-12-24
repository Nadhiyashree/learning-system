from fastapi import FastAPI

from .database import Base, engine
from .models import Course, CourseSkill, LearnerCourseProgress, LearningMaterial
from .routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Learning Recommendation API",
    version="1.0.0",
    description="Course management, skill mappings, learning materials, and rule-based learning recommendations.",
)
app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}
