"""Shared settings and data loading for the analysis scripts."""

import csv
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

# Study period. END is the last day with complete workout data.
# Final target: 2027-01-08. Update END whenever new workout data is added.
START = date(2025, 12, 1)
END = date(2026, 12, 18)

EXAM_TYPES = {"midterm", "final", "exam"}
MAIN_WINDOW = 7          # exam day + 7 days before it


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def all_days():
    return [START + timedelta(days=i) for i in range((END - START).days + 1)]


def load_data():
    """Return (workout days, exam days, excluded days)."""
    workout_days = {date.fromisoformat(r["date"]) for r in read_csv("macfit_workouts.csv")}
    exam_days = [date.fromisoformat(r["date"]) for r in read_csv("academic_events.csv")
                 if r["event_type"] in EXAM_TYPES]
    excluded = set()  # vacations are neither exam periods nor normal days
    for r in read_csv("periods.csv"):
        if r["period_type"] == "vacation":
            d, end = date.fromisoformat(r["start_date"]), date.fromisoformat(r["end_date"])
            while d <= end:
                excluded.add(d)
                d += timedelta(days=1)
    return workout_days, exam_days, excluded


def exam_window(exam_days, window=MAIN_WINDOW):
    """Days that fall on an exam or within `window` days before one."""
    return {e - timedelta(days=k) for e in exam_days for k in range(window + 1)}
