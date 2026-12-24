from fastapi import FastAPI

from backend.database import Base, engine
from backend.users import models as _user_models
from backend.users.routes import router as users_router


app = FastAPI(
    title="Smart Learning Management API",
    version="1.0.0",
)

app.include_router(users_router)

Base.metadata.create_all(bind=engine)
