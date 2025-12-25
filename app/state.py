from dataclasses import dataclass
from pathlib import Path
from .config import DATA_DIR, WEEKLY_FILENAME, MEASLES_FILENAME, MATERNAL_FILENAME

@dataclass
class DatasetPaths:
    weekly_csv: Path
    measles_xlsx: Path
    maternal_xlsx: Path

def get_dataset_paths() -> DatasetPaths:
    return DatasetPaths(
        weekly_csv=DATA_DIR / WEEKLY_FILENAME,
        measles_xlsx=DATA_DIR / MEASLES_FILENAME,
        maternal_xlsx=DATA_DIR / MATERNAL_FILENAME,
    )

def datasets_ready() -> bool:
    p = get_dataset_paths()
    return p.weekly_csv.exists() and p.measles_xlsx.exists() and p.maternal_xlsx.exists()
