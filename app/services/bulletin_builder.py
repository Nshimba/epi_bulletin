from datetime import datetime
from .loader import load_weekly, load_measles, load_maternal
from .transform import (
    latest_period, get_available_periods, weekly_and_ytd_frames,
    build_summary_table, measles_igm_by_province, maternal_weekly_by_province
)
from .charts import chart_top_indicators, chart_measles, chart_maternal

def build_bulletin_view(period: str | None = None) -> dict:
    weekly = load_weekly()
    measles = load_measles()
    maternal = load_maternal()

    periods = get_available_periods(weekly)
    chosen = period or (periods[-1] if periods else latest_period(weekly))

    week_df, ytd_df, _, _ = weekly_and_ytd_frames(weekly, chosen)
    summary_rows = build_summary_table(week_df, ytd_df, top_n=12)

    meas_payload = measles_igm_by_province(measles)
    mat_payload = maternal_weekly_by_province(maternal)

    return {
        "latest_period": chosen,
        "generated_on": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "periods": periods,
        "summary_rows": summary_rows,
        "key_highlights": [
            "Replace this bullet with your narrative summary for the week.",
            "Replace this bullet with key alerts/outbreak updates.",
            "Replace this bullet with any operational notes (surveillance, reporting, etc.).",
        ],
        "measles_notes": [
            "Replace with interpretation of IgM result patterns by province.",
            "Replace with actions: line listing, specimen quality, follow-up testing.",
            "Replace with vaccination / outbreak preparedness notes.",
        ],
        "maternal_notes": [
            "Replace with a short statement on weekly maternal deaths distribution.",
            "Replace with drivers/causes if available from narrative sources.",
            "Replace with actions: audit, referral strengthening, and follow-up.",
        ],
        "top_chart_html": chart_top_indicators(summary_rows, title=f"Top Notifiable Indicators - {chosen}"),
        "measles_chart_html": chart_measles(meas_payload),
        "maternal_chart_html": chart_maternal(mat_payload),
    }
