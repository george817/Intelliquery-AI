
from fastapi import FastAPI

from app.api.routes.health import router as health_router


app = FastAPI(
    title="IntelliQuery AI API",
    description="Research-driven, ambiguity-aware Text-to-SQL platform",
    version="0.1.0"
)


app.include_router(health_router)
