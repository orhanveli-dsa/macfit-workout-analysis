# Does the Semester Break My Training? 🏋️‍♂️📚

A personal data project that uses one year of my own gym and running history to test whether exam periods make me train less.

## Project Goal

As a university student, I noticed my workout routine seems to fall apart at certain times of the year. Instead of guessing, this project uses my own records to test *when* and *why* my training consistency changes.

The goal is to find out whether **exam periods** are what breaks my training routine, or whether other kinds of busy periods (weekly quizzes, a summer internship) have the same effect.

## Hypotheses

- **Null hypothesis (H0):** The probability that I train on a given day is the same during exam periods and on normal days.
- **Alternative hypothesis (H1):** The probability that I train on a given day is lower during exam periods.

An **exam period** is defined as each exam day plus the 7 days before it. Significance level: **α = 0.05**.

## Data Collection

All data is personal and covers **December 1, 2025 – November 30, 2026**.

1. **Workout history:** The MacFit app shows a monthly calendar with an icon for each session (gym training or outdoor run). I took screenshots of all 12 months and transcribed every session into a CSV file, one row per session.
2. **Exams and quizzes:** I listed the dates of all my midterms, finals and quizzes for Fall 2025, Spring 2026 and Fall 2026 from my course records, together with the course code and exam type.
3. **Special periods:** I added longer periods that could affect my routine: a summer internship (every weekday) and a vacation abroad.

No new data is collected during the semester; everything was already recorded before the project started.

## Data

All files live in [`data/`](data/).

| File | Content |
|---|---|
| [`macfit_workouts.csv`](data/macfit_workouts.csv) | My MacFit workout history, Dec 2025 – Nov 2026, transcribed from the app's calendar view. One row per session: `date`, `weekday`, `location` (`gym` / `outdoor`), `activity` (`regional_training` / `run`). |
| [`academic_events.csv`](data/academic_events.csv) | My exams (`midterm`, `final`, `exam`) and quizzes over the same period: `date`, `weekday`, `event_type`, `course`. |
| [`periods.csv`](data/periods.csv) | Longer periods: a summer internship and a vacation. The vacation is excluded from the test, since it is neither an exam period nor a normal day. |

**Information:** 147 sessions over 123 active days, 133 regional training sessions at the gym and 14 outdoor runs.

**Limitations:** The app does not record the intensity of each session, so the analysis focuses on **frequency and timing**. The gym is close to both my home and campus, so access to it did not change during the year.

## Method

1. Label every day from Dec 1, 2025 to Nov 30, 2026 as *exam period* or *normal day*.
2. Compare the share of days I trained in each group with a one-sided **Fisher's exact test**, and confirm it with a **permutation test**.
3. **Sensitivity analysis:** repeat the test with 3, 5, 7 and 10-day windows to check that the result does not depend on the window choice.
4. **Weekly check:** days are not fully independent, so also compare active days per week in exam weeks vs. normal weeks with a one-sided **Mann-Whitney U test**.

To reproduce:

```bash
pip install -r requirements.txt
python analysis/hypothesis_test.py
```

## Results

| Window | Exam-period days | Trained (exam) | Normal days | Trained (normal) | p (Fisher) |
|---|---|---|---|---|---|
| 3 days | 44 | 9.1% | 316 | 37.7% | 0.00005 |
| 5 days | 56 | 16.1% | 304 | 37.5% | 0.001 |
| **7 days** | **67** | **14.9%** | **293** | **38.6%** | **0.0001** |
| 10 days | 79 | 16.5% | 281 | 39.1% | 0.00008 |

- **Weekly check:** 1.31 active days per week in exam weeks vs. 2.68 in normal weeks (p = 0.002).
- **Conclusion:** **H0 is rejected.** I train significantly less during exam periods, and the result holds for every window size.

**Additional observations**
- I usually return to the gym the day after an exam ends.
- Weekly quizzes do not reduce my training, only exams do.
- My summer internship (every weekday) did not reduce my training either, so the drop is linked to exams rather than to being busy in general.

## Repository Structure

```
├── data/
│   ├── macfit_workouts.csv    # personal workout log
│   ├── academic_events.csv    # exams and quizzes
│   └── periods.csv            # internship and vacation
├── analysis/
│   └── hypothesis_test.py     # H0 test, sensitivity analysis, weekly check
├── requirements.txt
└── README.md
```

---
*Course project for DSA, Sabancı University, Fall 2026.*
