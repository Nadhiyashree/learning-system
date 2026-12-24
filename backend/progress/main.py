from fastapi import FastAPI

from .database import Base, engine
from .models import AssessmentResult, CourseProgress, LearningReport
from .routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Progress Tracking and Reports API",
    version="1.0.0",
    description="Course progress, assessment results, progress summaries, and final learning reports.",
)
app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}
