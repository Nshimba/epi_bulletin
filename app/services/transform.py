import re
import pandas as pd

def parse_period(period: str) -> tuple[int | None, int | None]:
    m = re.match(r"(\d{4})W(\d+)", str(period))
    if not m:
        return (None, None)
    return (int(m.group(1)), int(m.group(2)))

def add_year_week(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df[["year","week"]] = df["period"].apply(lambda x: pd.Series(parse_period(x)))
    return df

def get_available_periods(weekly: pd.DataFrame) -> list[str]:
    weekly = add_year_week(weekly)
    periods = weekly.dropna(subset=["year","week"])[["year","week","period"]].drop_duplicates()
    periods = periods.sort_values(["year","week"])
    return periods["period"].tolist()

def latest_period(weekly: pd.DataFrame) -> str:
    weekly = add_year_week(weekly)
    latest_year = int(weekly["year"].max())
    latest_week = int(weekly.loc[weekly["year"]==latest_year, "week"].max())
    return f"{latest_year}W{latest_week}"

def weekly_and_ytd_frames(weekly: pd.DataFrame, period: str):
    weekly = add_year_week(weekly)
    year, week = parse_period(period)
    if year is None or week is None:
        year, week = parse_period(latest_period(weekly))
    week_df = weekly[(weekly["year"]==year) & (weekly["week"]==week)].copy()
    ytd_df  = weekly[(weekly["year"]==year) & (weekly["week"]<=week)].copy()
    return week_df, ytd_df, int(year), int(week)

def build_summary_table(week_df: pd.DataFrame, ytd_df: pd.DataFrame, top_n: int = 12) -> list[dict]:
    id_cols = {"orgUnit_name","period","year","week"}
    indicator_cols = [c for c in week_df.columns if c not in id_cols]

    for c in indicator_cols:
        week_df[c] = pd.to_numeric(week_df[c], errors="coerce")
        ytd_df[c]  = pd.to_numeric(ytd_df[c], errors="coerce")

    week_totals = week_df[indicator_cols].sum(numeric_only=True).sort_values(ascending=False)
    top = week_totals[week_totals > 0].head(top_n)

    rows = []
    for ind, wval in top.items():
        cval = float(ytd_df[ind].sum(skipna=True))
        rows.append({"indicator": str(ind), "week_total": int(round(wval)), "cumulative_total": int(round(cval))})
    return rows

def measles_igm_by_province(measles: pd.DataFrame) -> dict:
    tmp = pd.DataFrame({
        "province": measles.get("Province Of Residence").astype(str).str.strip(),
        "igm": measles.get("IgM Results")
    })
    tmp = tmp[tmp["province"].notna() & (tmp["province"]!="nan")]
    counts = tmp.groupby(["province","igm"]).size().unstack(fill_value=0)
    return {
        "provinces": counts.index.tolist(),
        "series": {str(col): counts[col].tolist() for col in counts.columns},
    }

def maternal_weekly_by_province(maternal: pd.DataFrame) -> dict:
    df = maternal.copy()
    if df.shape[1] < 2:
        return {"provinces": [], "weekly": [], "cumulative": []}

    province_col = df.columns[0]
    weekly_col = df.columns[1]
    cumulative_col = df.columns[-1] if df.shape[1] >= 3 else df.columns[1]

    out = df.iloc[1:].copy()
    out = out.rename(columns={province_col: "province", weekly_col: "weekly_deaths", cumulative_col: "cumulative_deaths"})
    out["weekly_deaths"] = pd.to_numeric(out["weekly_deaths"], errors="coerce")
    out["cumulative_deaths"] = pd.to_numeric(out["cumulative_deaths"], errors="coerce")
    out = out[out["province"].notna()]
    out = out[~out["province"].astype(str).str.contains("Total", case=False, na=False)]
    out = out.sort_values("weekly_deaths", ascending=False)

    return {
        "provinces": out["province"].astype(str).tolist(),
        "weekly": out["weekly_deaths"].fillna(0).astype(int).tolist(),
        "cumulative": out["cumulative_deaths"].fillna(0).astype(int).tolist(),
    }
