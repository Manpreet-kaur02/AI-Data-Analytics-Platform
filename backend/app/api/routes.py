from fastapi import APIRouter
from app.models.request_models import ScrapeRequest

router = APIRouter()


@router.get("/")
def home():
    return {
        "status": "success",
        "message": "Welcome Partner 🚀",
        "project": "AI Data Analytics Platform"
    }


@router.get("/health")
def health():
    return {
        "status": "Backend Running Successfully"
    }

@router.post("/scrape")
def scrape(request: ScrapeRequest):

    return {
        "status": "success",
        "url_received": request.url
    }