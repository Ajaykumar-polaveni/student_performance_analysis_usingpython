# Student Exam Performance Analysis

A Python project that analyzes student exam score data to find subject-wise
performance, pass/fail rates, top performers, and the relationship between
study hours and scores — built with Pandas, NumPy, and Matplotlib, using
a simple OOP structure (same pattern as the Retail Sales Data Analysis
project).

## Files
- `generate_data.py` — creates a synthetic (but realistic) student scores
  dataset with intentional messiness (missing values, duplicates, bad
  entries), saved to `data/student_scores.csv`.
- `analysis.py` — the main project. Contains the `StudentPerformanceAnalyzer`
  class that cleans the data and computes insights.
- `output/` — saved charts (`subject_averages.png`, `pass_fail_rate.png`,
  `study_hours_vs_score.png`).

## How to run
```bash
pip install pandas numpy matplotlib
python generate_data.py   # creates the dataset (only needed once)
python analysis.py        # runs cleaning + analysis + saves charts
```

## What the code does (read this before your interview)

### 1. Data Cleaning (`clean_data`)
- Drops exact duplicate rows.
- Drops rows where `StudyHours` is missing (needed for the study-hours
  vs score analysis).
- Fills missing `Gender` with `"Unknown"` instead of deleting the row —
  the exam scores are still valid data even without gender.
- Removes rows with impossible scores (below 0 or above 100) — data
  entry errors.
- Adds two new columns: `Average` (mean of the three subject scores) and
  `Result` (`"Pass"` if Average >= 40, else `"Fail"`).

**Why this matters in an interview:** same reasoning pattern as Retail
Sales — decide per column whether a missing/bad value makes the row
unusable (drop it) or whether the row is still useful without it (fill
it). Here, `StudyHours` is critical for one specific analysis, so it's
dropped; `Gender` is just descriptive, so it's filled.

### 2. Analysis methods
- `subject_averages()` — mean score per subject.
- `pass_fail_rate()` — counts and percentages of Pass/Fail using
  `.value_counts()`.
- `top_students(n)` — sorts by `Average` descending, takes top N.
- `group_performance()` — average score per Group, using
  `groupby → mean → sort` (same pattern as Retail Sales' `groupby → sum → sort`).
- `study_hours_correlation()` — uses `.corr()` to measure how strongly
  study hours and average score move together (a value close to +1
  means a strong positive relationship).

### 3. Why a class (OOP)?
Same reason as Retail Sales: `StudentPerformanceAnalyzer` bundles the
data (`self.df`) with the methods that operate on it, so you load and
clean the data once, then every method (`subject_averages`, `top_students`,
etc.) can access it automatically without passing it around manually.

### 4. Visualizations
- Bar chart — average score per subject.
- Pie chart — pass/fail rate.
- Scatter plot — study hours vs average score (shows the positive
  relationship visually).

## Key insights you can talk about
- Roughly **93% of students passed**, 7% failed, based on the 40-mark
  pass threshold used.
- There's a **strong positive correlation (~0.87)** between study hours
  and average score — more study hours clearly associates with higher
  scores in this dataset.
- Subject averages are fairly close across Math, Science, and English,
  with Science slightly ahead.
- Group-wise performance is fairly even across Groups A–D, with only
  small differences.

## Possible follow-up questions to prepare for
- "What does a correlation of 0.87 actually mean?" → It means there's a
  strong positive linear relationship — as study hours increase, scores
  tend to increase too. It doesn't prove study hours *causes* higher
  scores, just that they move together strongly in this data.
- "Why did you choose 40 as the pass mark?" → It's a common baseline
  pass threshold; in a real dataset I'd use whatever the actual grading
  policy specifies.
- "How would you check if this relationship is statistically significant?"
  → Mention that you could look at a p-value from a correlation test, or
  fit a simple linear regression — good honest answer if you haven't done
  this yet: "I used `.corr()` for a quick check; a formal significance
  test would be a good next step."
- "What would you add next?" → Ideas: breaking down performance by
  Gender, looking at whether specific subjects benefit more from study
  hours than others, or building a simple regression model to predict
  scores from study hours.
