from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .routes.page_routes import router as page_router
from .routes.upload_routes import router as upload_router
from .routes.api_routes import router as api_router

app = FastAPI(title="Epidemiological Bulletin Web")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(page_router)
app.include_router(upload_router)
app.include_router(api_router)
