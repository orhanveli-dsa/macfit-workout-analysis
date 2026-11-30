# Does the Semester Break My Training? 🏋️‍♂️📚

A personal data project analyzing one year of my own gym and running history to see how academic life (exams, holidays, semester breaks) and seasons shape my exercise habits.

## Motivation

As a university student, I noticed my workout routine seems to fall apart at certain times of the year. Instead of guessing, this project uses my own records to test *when* and *why* my training consistency changes.

## Data

**Primary dataset (personal):** My MacFit app workout history, December 2025 – November 2026, manually transcribed from the app's calendar view into [`data/macfit_workouts.csv`](data/macfit_workouts.csv).

| Column | Description |
|---|---|
| `date` | Date of the session (YYYY-MM-DD) |
| `weekday` | Day of the week |
| `location` | `gym` (MacFit club) or `outdoor` |
| `activity` | `regional_training` (gym) or `run` (outdoor) |

Each row is one session, so a day with two sessions has two rows.

**Snapshot:** 147 sessions over 123 active days, 133 regional training sessions at the gym and 14 outdoor runs.

**Limitations:** The app shows only the date and type of each session. It does not record duration, time of day or intensity, so the analysis focuses on **frequency and timing**.

**Planned enrichment data (public):**
- Sabancı University academic calendar (exam weeks, breaks)
- Official public holidays in Türkiye
- Daily weather in Istanbul (temperature, precipitation)

## Research Questions & Hypotheses

1. **Exams:** My workout frequency drops significantly during midterm and final exam periods.
2. **Holidays & breaks:** Long gaps in training coincide with public holidays and semester breaks.
3. **Seasonality & weather:** Outdoor runs happen mainly in warm, dry months, and weather affects whether I train outside.
4. **Weekly rhythm:** My training is concentrated in the middle of the week rather than on weekends.

## Methodology (planned)

- Exploratory data analysis: weekly and monthly session counts, weekday distribution, gaps between sessions
- Label each day by academic period (regular week / exam week / break / holiday)
- Compare training frequency across periods with statistical tests
- Join with weather data to model the chance of an outdoor run
- Visualize the year as a calendar heatmap, annotated with exams and holidays

## Possible Extensions

If time allows, the analysis can be enriched with other personal data that has already been recorded (no new data collection during the semester):

- **Apple Health / Apple Watch:** workout duration, heart rate, step count and sleep, to see not only *whether* I trained but *how* the training went
- **Spotify listening history:** what I listen to on training days, and whether music tempo relates to how often or how long I train
- **Ramadan period and religious holidays:** whether fasting periods and holiday weeks change my training routine

## Repository Structure

```
├── data/
│   └── macfit_workouts.csv    # personal workout log
├── notebooks/                 # analysis notebooks (coming soon)
└── README.md
```

## Status

- [x] Data collection and transcription
- [ ] Collect academic calendar, holiday and weather data
- [ ] Exploratory data analysis
- [ ] Hypothesis testing
- [ ] Final presentation

---
*Course project for DSA, Sabancı University, Fall 2026.*
# Does the Semester Break My Training? 🏋️‍♂️📚

A personal data project analyzing one year of my own gym and running history to see how academic life (exams, holidays, semester breaks) and seasons shape my exercise habits.

## Motivation

As a university student, I noticed my workout routine seems to fall apart at certain times of the year. Instead of guessing, this project uses my own records to test *when* and *why* my training consistency changes.

## Data

**Primary dataset (personal):** My MacFit app workout history, December 2025 – November 2026, manually transcribed from the app's calendar view into [`data/macfit_workouts.csv`](data/macfit_workouts.csv).

| Column | Description |
|---|---|
| `date` | Date of the session (YYYY-MM-DD) |
| `weekday` | Day of the week |
| `location` | `gym` (MacFit club) or `outdoor` |
| `activity` | `regional_training` (gym) or `run` (outdoor) |

Each row is one session, so a day with two sessions has two rows.

**Snapshot:** 147 sessions over 123 active days, 133 regional training sessions at the gym and 14 outdoor runs.

**Limitations:** The app shows only the date and type of each session. It does not record duration, time of day or intensity, so the analysis focuses on **frequency and timing**.

**Planned enrichment data (public):**
- Sabancı University academic calendar (exam weeks, breaks)
- Official public holidays in Türkiye
- Daily weather in Istanbul (temperature, precipitation)

## Research Questions & Hypotheses

1. **Exams:** My workout frequency drops significantly during midterm and final exam periods.
2. **Holidays & breaks:** Long gaps in training coincide with public holidays and semester breaks.
3. **Seasonality & weather:** Outdoor runs happen mainly in warm, dry months, and weather affects whether I train outside.
4. **Weekly rhythm:** My training is concentrated in the middle of the week rather than on weekends.

## Methodology (planned)

- Exploratory data analysis: weekly and monthly session counts, weekday distribution, gaps between sessions
- Label each day by academic period (regular week / exam week / break / holiday)
- Compare training frequency across periods with statistical tests
- Join with weather data to model the chance of an outdoor run
- Visualize the year as a calendar heatmap, annotated with exams and holidays

## Repository Structure

```
├── data/
│   └── macfit_workouts.csv    # personal workout log
├── notebooks/                 # analysis notebooks (coming soon)
└── README.md
```

## Status

- [x] Data collection and transcription
- [ ] Collect academic calendar, holiday and weather data
- [ ] Exploratory data analysis
- [ ] Hypothesis testing
- [ ] Final presentation

---
*Course project for DSA, Sabancı University, Fall 2026.*
