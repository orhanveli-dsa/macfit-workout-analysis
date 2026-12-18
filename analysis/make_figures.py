"""
Make the figures used in the README.

Run from the repository root:
    python analysis/make_figures.py
"""

from datetime import timedelta
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle

from common import END, MAIN_WINDOW, START, all_days, exam_window, load_data

OUT = Path(__file__).resolve().parent.parent / "figures"

# Palette (light mode, white surface)
BLUE = "#257de0"        # trained / normal days
ORANGE = "#f47230"      # exams
EMPTY = "#ececec"       # no training
TEXT = "#191919"
TEXT_2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"

plt.rcParams.update({
    "font.size": 11, "text.color": TEXT, "axes.labelcolor": TEXT_2,
    "xtick.color": TEXT_2, "ytick.color": TEXT_2, "axes.edgecolor": AXIS,
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 200,
})


def calendar_heatmap(workout_days, exam_days):
    """One cell per day: blue = trained, gray = no training, orange ring = exam day."""
    first_monday = START - timedelta(days=START.weekday())
    n_weeks = (END - first_monday).days // 7 + 1
    fig, ax = plt.subplots(figsize=(14, 3.4))
    exam_set = set(exam_days)
    month_ticks = []
    for d in all_days():
        col = (d - first_monday).days // 7
        row = d.weekday()
        color = BLUE if d in workout_days else EMPTY
        ax.add_patch(Rectangle((col + 0.08, 6 - row + 0.08), 0.84, 0.84,
                               facecolor=color, edgecolor="none"))
        if d in exam_set:
            ax.add_patch(Rectangle((col + 0.02, 6 - row + 0.02), 0.96, 0.96,
                                   facecolor="none", edgecolor=ORANGE, linewidth=2.2))
        if d.day == 1:
            month_ticks.append((col, d.strftime("%b %Y" if d.month == 1 else "%b")))
    ax.set_xlim(0, n_weeks)
    ax.set_ylim(0, 7)
    ax.set_aspect("equal")
    ax.set_yticks([6.5, 4.5, 2.5, 0.5], ["Mon", "Wed", "Fri", "Sun"])
    ax.set_xticks([c + 0.5 for c, _ in month_ticks], [m for _, m in month_ticks])
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.legend(handles=[Patch(facecolor=BLUE, label="Trained"),
                       Patch(facecolor=EMPTY, label="No training"),
                       Patch(facecolor="none", edgecolor=ORANGE, linewidth=2, label="Exam day")],
              loc="upper left", bbox_to_anchor=(0, -0.12), ncol=3, frameon=False)
    ax.set_title(f"Every day from {START:%b %d, %Y} to {END:%b %d, %Y}",
                 loc="left", fontsize=13, pad=10)
    fig.tight_layout()
    fig.savefig(OUT / "calendar.png", bbox_inches="tight")
    plt.close(fig)


def exam_vs_normal(workout_days, exam_days, excluded):
    in_window = exam_window(exam_days, MAIN_WINDOW)
    exam = [d for d in all_days() if d in in_window and d not in excluded]
    normal = [d for d in all_days() if d not in in_window and d not in excluded]
    rates = [sum(d in workout_days for d in g) / len(g) * 100 for g in (exam, normal)]
    labels = [f"Exam periods\n({len(exam)} days)", f"Normal days\n({len(normal)} days)"]

    fig, ax = plt.subplots(figsize=(6, 4.2))
    bars = ax.bar(labels, rates, color=[ORANGE, BLUE], width=0.55)
    for b, r in zip(bars, rates):
        ax.text(b.get_x() + b.get_width() / 2, r + 1, f"{r:.1f}%",
                ha="center", va="bottom", fontsize=13, fontweight="bold")
    ax.set_ylim(0, max(rates) * 1.25)
    ax.set_ylabel("Share of days I trained (%)")
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0, labelsize=11, labelcolor=TEXT)
    ax.set_title(f"I train much less in exam periods\n(exam day + {MAIN_WINDOW} days before)",
                 loc="left", fontsize=13)
    fig.tight_layout()
    fig.savefig(OUT / "exam_vs_normal.png", bbox_inches="tight")
    plt.close(fig)


def exam_clusters(exam_days, gap=7):
    """Group exams that are at most `gap` days apart into one exam period."""
    days = sorted(set(exam_days))
    clusters = [[days[0]]]
    for d in days[1:]:
        if (d - clusters[-1][-1]).days <= gap:
            clusters[-1].append(d)
        else:
            clusters.append([d])
    return [(c[0], c[-1]) for c in clusters]


def around_exams(workout_days, exam_days, excluded):
    """Share of days trained before the first exam, during, and after the last exam of each period."""
    in_range = lambda d: START <= d <= END and d not in excluded
    bins = [("8-10 days\nbefore", -10, -8), ("4-7 days\nbefore", -7, -4), ("1-3 days\nbefore", -3, -1),
            ("During\nexams", None, None), ("1-3 days\nafter", 1, 3), ("4-7 days\nafter", 4, 7)]
    values = {label: [] for label, _, _ in bins}
    for first, last in exam_clusters(exam_days):
        for label, lo, hi in bins:
            if lo is None:
                days = [first + timedelta(days=i) for i in range((last - first).days + 1)]
            elif lo < 0:
                days = [first + timedelta(days=k) for k in range(lo, hi + 1)]
            else:
                days = [last + timedelta(days=k) for k in range(lo, hi + 1)]
            values[label] += [d in workout_days for d in days if in_range(d)]

    labels = [b[0] for b in bins]
    rates = [100 * sum(values[l]) / len(values[l]) for l in labels]
    counts = [len(values[l]) for l in labels]
    colors = [ORANGE] * 4 + [BLUE] * 2

    in_window = exam_window(exam_days, MAIN_WINDOW)
    normal = [d for d in all_days() if d not in in_window and d not in excluded]
    baseline = 100 * sum(d in workout_days for d in normal) / len(normal)

    fig, ax = plt.subplots(figsize=(9, 4.4))
    bars = ax.bar(range(len(labels)), rates, color=colors, width=0.6)
    for b, r, n in zip(bars, rates, counts):
        ax.text(b.get_x() + b.get_width() / 2, r + 1, f"{r:.0f}%",
                ha="center", va="bottom", fontsize=12, fontweight="bold")
        ax.text(b.get_x() + b.get_width() / 2, 1.5, f"n={n}",
                ha="center", va="bottom", fontsize=9, color="white")
    ax.axhline(baseline, color=TEXT_2, linestyle="--", linewidth=1.5)
    ax.text(len(labels) - 0.6, baseline + 1, f"Normal days: {baseline:.0f}%",
            ha="right", va="bottom", color=TEXT_2, fontsize=10)
    ax.set_xticks(range(len(labels)), labels)
    ax.tick_params(axis="x", length=0, labelcolor=TEXT)
    ax.set_ylim(0, max(rates + [baseline]) * 1.25)
    ax.set_ylabel("Share of days I trained (%)")
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.set_title("Training fades before exams and jumps back right after",
                 loc="left", fontsize=13)
    fig.tight_layout()
    fig.savefig(OUT / "around_exams.png", bbox_inches="tight")
    plt.close(fig)
    return dict(zip(labels, zip(rates, counts)))


def main():
    OUT.mkdir(exist_ok=True)
    workout_days, exam_days, excluded = load_data()
    calendar_heatmap(workout_days, exam_days)
    exam_vs_normal(workout_days, exam_days, excluded)
    around_exams(workout_days, exam_days, excluded)
    print(f"Saved figures to {OUT}")


if __name__ == "__main__":
    main()
