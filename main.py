from fastapi import FastAPI

import models
from config import settings
from database import Base, engine
from controllers.organization_controller import router as organization_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0"
)

app.include_router(organization_router)


@app.get("/health")
def health():
    return {"status": "UP", "application": settings.APP_NAME}
