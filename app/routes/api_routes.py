from fastapi import APIRouter
from ..services.bulletin_builder import build_bulletin_view

router = APIRouter(prefix="/api")

@router.get("/bulletin")
def bulletin_api(period: str | None = None):
    return build_bulletin_view(period=period)
