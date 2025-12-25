from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from ..state import datasets_ready
from ..services.bulletin_builder import build_bulletin_view

templates = Jinja2Templates(directory="app/templates")
router = APIRouter()

@router.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "datasets_ready": datasets_ready(),
    })

@router.get("/bulletin", response_class=HTMLResponse)
def bulletin(request: Request, period: str | None = None):
    if not datasets_ready():
        return RedirectResponse(url="/", status_code=302)

    view = build_bulletin_view(period=period)

    return templates.TemplateResponse("bulletin.html", {
        "request": request,
        **view,
    })
