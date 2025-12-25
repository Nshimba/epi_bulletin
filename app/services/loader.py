import pandas as pd
from ..state import get_dataset_paths

def load_weekly() -> pd.DataFrame:
    return pd.read_csv(get_dataset_paths().weekly_csv)

def load_measles() -> pd.DataFrame:
    return pd.read_excel(get_dataset_paths().measles_xlsx)

def load_maternal() -> pd.DataFrame:
    return pd.read_excel(get_dataset_paths().maternal_xlsx)
