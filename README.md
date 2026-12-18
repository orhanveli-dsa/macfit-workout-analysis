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

All data is personal. The study period starts on **December 1, 2025** and currently runs to **December 18, 2026**; it will be extended to **January 8, 2027** so that my Fall 2026 finals are included.

1. **Workout history:** The MacFit app shows a monthly calendar with an icon for each session (gym training or outdoor run). I took a screenshot of each month and transcribed every session into a CSV file, one row per session.
2. **Exams and quizzes:** I listed the dates of all my midterms, finals and quizzes for Fall 2025, Spring 2026 and Fall 2026 from my course records, together with the course code and exam type.
3. **Special periods:** I added my summer internship (every weekday), a longer period that could affect my routine.

The data up to November 30, 2026 was already recorded before the project started. December 2026 and early January 2027 are added afterwards from the same app; the app logs every check-in automatically, so I do not change how I train or record anything by hand.

## Data

All files live in [`data/`](data/).

| File | Content |
|---|---|
| [`macfit_workouts.csv`](data/macfit_workouts.csv) | My MacFit workout history, transcribed from the app's calendar view. One row per session: `date`, `weekday`, `location` (`gym` / `outdoor`), `activity` (`regional_training` / `run`). |
| [`academic_events.csv`](data/academic_events.csv) | My exams (`midterm`, `final`, `exam`) and quizzes over the same period: `date`, `weekday`, `event_type`, `course`. |
| [`periods.csv`](data/periods.csv) | Longer periods: my summer internship (start date, end date, type). |

**Information:** 158 sessions over 134 active days, 143 regional training sessions at the gym and 15 outdoor runs (through December 18, 2026).

**Limitations:** The app does not record the intensity of each session, so the analysis focuses on **frequency and timing**. The gym is close to both my home and campus, so access to it did not change during the year.

## Method

1. Label every day of the study period as *exam period* or *normal day*.
2. Compare the share of days I trained in each group with a one-sided **Fisher's exact test**, and confirm it with a **permutation test**.
3. **Sensitivity analysis:** repeat the test with 3, 5, 7 and 10-day windows to check that the result does not depend on the window choice.
4. **Weekly check:** days are not fully independent, so also compare active days per week in exam weeks vs. normal weeks with a one-sided **Mann-Whitney U test**.
5. **Secondary analyses:** check whether other busy periods have the same effect, using only days outside exam periods:
   - *Quizzes:* all quizzes fall on Fridays, so quiz Fridays are compared with other Fridays (Fisher's exact test).
   - *Internship:* full weeks during the internship are compared with other full weeks (Mann-Whitney U test).

To reproduce:

```bash
pip install -r requirements.txt
cd analysis
python hypothesis_test.py   # statistical tests
python make_figures.py      # figures in figures/
```

The study period is set in [`analysis/common.py`](analysis/common.py) (`START`, `END`).

## Results

| Window | Exam-period days | Trained (exam) | Normal days | Trained (normal) | p (Fisher) |
|---|---|---|---|---|---|
| 3 days | 48 | 10.4% | 335 | 38.5% | 0.00004 |
| 5 days | 62 | 19.4% | 321 | 38.0% | 0.003 |
| **7 days** | **75** | **18.7%** | **308** | **39.0%** | **0.0005** |
| 10 days | 90 | 21.1% | 293 | 39.2% | 0.0009 |

- **Weekly check:** 1.65 active days per week in exam weeks vs. 2.75 in normal weeks (p = 0.006).
- **Conclusion:** **H0 is rejected.** I train significantly less during exam periods, and the result holds for every window size.

**Secondary analyses** (outside exam periods, one-sided tests for *less* training)

| Comparison | Group | Other days / weeks | p |
|---|---|---|---|
| Quiz Fridays vs. other Fridays | 37.5% of 8 days | 43.2% of 37 days | 0.54 |
| Internship weeks vs. other weeks | 2.43 active days/week (7 weeks) | 2.81 active days/week (31 weeks) | 0.25 |

Neither difference is significant. Quizzes and the internship come with at most a small drop, while exam periods cut my training roughly in half. The samples here are small (8 quiz days, 7 internship weeks), so these results show no clear effect rather than proving there is none.

**Additional observation:** in the first three days after an exam period ends, I train on 47% of days, more than on normal days (39%).

*Results above use data through December 18, 2026 and will be updated once the study period reaches January 8, 2027.*

## Figures

![Calendar of every day in the study period](figures/calendar.png)

The long gray stretches line up with exam weeks (orange outlines), especially the finals in January and June 2026 and the midterms in November 2026.

![Share of days trained in exam periods vs. normal days](figures/exam_vs_normal.png)

![Share of days trained before, during and after exam periods](figures/around_exams.png)

Exams that are at most 7 days apart are grouped into one exam period. Training drops the closer an exam gets, is almost zero during exams, and jumps back above my normal rate in the first three days after the last exam.

## Repository Structure

```
├── data/
│   ├── macfit_workouts.csv    # personal workout log
│   ├── academic_events.csv    # exams and quizzes
│   └── periods.csv            # summer internship
├── analysis/
│   ├── common.py              # study period and data loading
│   ├── hypothesis_test.py     # H0 test, sensitivity analysis, weekly check
│   └── make_figures.py        # figures for this README
├── figures/                   # generated charts
├── requirements.txt
└── README.md
```

---
*Course project for DSA, Sabancı University, Fall 2026.*
