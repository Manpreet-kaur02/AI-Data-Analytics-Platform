from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="AI Data Analytics Platform",
    version="1.0.0"
)

app.include_router(router)