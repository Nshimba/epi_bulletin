from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "app" / "data_store" / "uploads"

ALLOWED_EXTENSIONS = {".csv", ".xlsx"}
MAX_UPLOAD_MB = 50

WEEKLY_FILENAME = "weekly_data_by_province.csv"
MEASLES_FILENAME = "measles_lab.xlsx"
MATERNAL_FILENAME = "Maternal deaths.xlsx"
