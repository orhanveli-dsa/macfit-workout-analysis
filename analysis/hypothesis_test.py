"""
Hypothesis test: do exam periods reduce how often I train?

H0: The probability that I train on a given day is the same in exam periods and on normal days.
H1: The probability that I train on a given day is lower in exam periods.

Run from the repository root:
    python analysis/hypothesis_test.py
"""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

from scipy.stats import fisher_exact, mannwhitneyu

DATA = Path(__file__).resolve().parent.parent / "data"
START, END = date(2025, 12, 1), date(2026, 11, 30)
EXAM_TYPES = {"midterm", "final", "exam"}
MAIN_WINDOW = 7          # exam day + 7 days before it
SENSITIVITY_WINDOWS = [3, 5, 7, 10]
N_PERMUTATIONS = 20_000
ALPHA = 0.05


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_data():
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


def all_days():
    return [START + timedelta(days=i) for i in range((END - START).days + 1)]


def exam_window(exam_days, window):
    return {e - timedelta(days=k) for e in exam_days for k in range(window + 1)}


def daily_test(workout_days, exam_days, excluded, window, seed=0):
    in_window = exam_window(exam_days, window)
    exam = [d for d in all_days() if d in in_window and d not in excluded]
    normal = [d for d in all_days() if d not in in_window and d not in excluded]
    trained_exam = sum(d in workout_days for d in exam)
    trained_normal = sum(d in workout_days for d in normal)

    table = [[trained_exam, len(exam) - trained_exam],
             [trained_normal, len(normal) - trained_normal]]
    _, p_fisher = fisher_exact(table, alternative="less")

    # Permutation test: shuffle the exam / normal labels across days
    observed = trained_exam / len(exam) - trained_normal / len(normal)
    values = [d in workout_days for d in exam + normal]
    rng = random.Random(seed)
    hits = 0
    for _ in range(N_PERMUTATIONS):
        rng.shuffle(values)
        diff = sum(values[:len(exam)]) / len(exam) - sum(values[len(exam):]) / len(normal)
        hits += diff <= observed
    p_perm = (hits + 1) / (N_PERMUTATIONS + 1)

    return {
        "window": window,
        "exam_days": len(exam), "exam_rate": trained_exam / len(exam),
        "normal_days": len(normal), "normal_rate": trained_normal / len(normal),
        "p_fisher": p_fisher, "p_perm": p_perm,
    }


def weekly_test(workout_days, exam_days, excluded, window):
    """Robustness check: days are not independent, so also compare whole weeks."""
    in_window = exam_window(exam_days, window)
    week_start = START - timedelta(days=START.weekday())
    exam_weeks, normal_weeks = [], []
    while week_start <= END:
        week = [week_start + timedelta(days=i) for i in range(7)]
        week = [d for d in week if START <= d <= END]
        if week and not any(d in excluded for d in week):
            sessions = sum(d in workout_days for d in week) * 7 / len(week)
            (exam_weeks if any(d in in_window for d in week) else normal_weeks).append(sessions)
        week_start += timedelta(days=7)
    _, p = mannwhitneyu(exam_weeks, normal_weeks, alternative="less")
    return exam_weeks, normal_weeks, p


def main():
    workout_days, exam_days, excluded = load_data()

    print("Daily test (one-sided, H1: exam rate < normal rate)")
    print(f"{'window':>6} {'exam days':>9} {'exam rate':>9} {'normal days':>11} "
          f"{'normal rate':>11} {'p (Fisher)':>11} {'p (perm.)':>10}")
    for w in SENSITIVITY_WINDOWS:
        r = daily_test(workout_days, exam_days, excluded, w)
        marker = "  <- main" if w == MAIN_WINDOW else ""
        print(f"{w:>6} {r['exam_days']:>9} {r['exam_rate']:>9.1%} {r['normal_days']:>11} "
              f"{r['normal_rate']:>11.1%} {r['p_fisher']:>11.2g} {r['p_perm']:>10.2g}{marker}")

    exam_w, normal_w, p_week = weekly_test(workout_days, exam_days, excluded, MAIN_WINDOW)
    print("\nWeekly check (Mann-Whitney U, one-sided)")
    print(f"exam weeks: {len(exam_w)}, mean {sum(exam_w) / len(exam_w):.2f} active days/week")
    print(f"normal weeks: {len(normal_w)}, mean {sum(normal_w) / len(normal_w):.2f} active days/week")
    print(f"p = {p_week:.2g}")

    main_p = daily_test(workout_days, exam_days, excluded, MAIN_WINDOW)["p_fisher"]
    verdict = "Reject H0" if main_p < ALPHA else "Fail to reject H0"
    print(f"\nConclusion (alpha = {ALPHA}, {MAIN_WINDOW}-day window): {verdict}")


if __name__ == "__main__":
    main()
