from fastapi import APIRouter, Request, UploadFile, File
from fastapi.responses import RedirectResponse
import shutil

from ..config import DATA_DIR, WEEKLY_FILENAME, MEASLES_FILENAME, MATERNAL_FILENAME

router = APIRouter()

def _save(upload: UploadFile, dest_name: str) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    dest_path = DATA_DIR / dest_name
    with dest_path.open("wb") as f:
        shutil.copyfileobj(upload.file, f)

@router.post("/upload")
def upload_files(
    request: Request,
    weekly_csv: UploadFile = File(...),
    measles_xlsx: UploadFile = File(...),
    maternal_xlsx: UploadFile = File(...),
):
    _save(weekly_csv, WEEKLY_FILENAME)
    _save(measles_xlsx, MEASLES_FILENAME)
    _save(maternal_xlsx, MATERNAL_FILENAME)
    return RedirectResponse(url="/bulletin", status_code=302)
