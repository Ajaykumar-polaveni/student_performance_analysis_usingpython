"""
generate_data.py
----------------
Creates a realistic synthetic student exam performance dataset.
Includes intentional messiness (missing values, duplicates, bad entries)
so the cleaning step in analysis.py has real work to do.
"""

import numpy as np
import pandas as pd

np.random.seed(21)

n_students = 500
genders = ["Male", "Female"]
groups = ["Group A", "Group B", "Group C", "Group D"]
subjects = ["Math", "Science", "English"]

rows = []
student_id = 1

for _ in range(n_students):
    gender = np.random.choice(genders)
    group = np.random.choice(groups)
    study_hours = round(np.random.uniform(0, 10), 1)

    # Scores loosely depend on study hours, plus randomness
    base = 40 + study_hours * 4
    math_score = int(np.clip(np.random.normal(base, 12), 0, 100))
    science_score = int(np.clip(np.random.normal(base, 12), 0, 100))
    english_score = int(np.clip(np.random.normal(base, 10), 0, 100))

    rows.append({
        "StudentID": student_id,
        "Gender": gender,
        "Group": group,
        "StudyHours": study_hours,
        "MathScore": math_score,
        "ScienceScore": science_score,
        "EnglishScore": english_score,
    })
    student_id += 1

df = pd.DataFrame(rows)

# ---- Introduce realistic messiness ----
# 1. Missing StudyHours
missing_idx = np.random.choice(df.index, size=15, replace=False)
df.loc[missing_idx, "StudyHours"] = np.nan

# 2. Missing Gender
missing_idx2 = np.random.choice(df.index, size=10, replace=False)
df.loc[missing_idx2, "Gender"] = np.nan

# 3. Duplicate rows
dupes = df.sample(10, random_state=3)
df = pd.concat([df, dupes], ignore_index=True)

# 4. A few impossible scores (data entry errors, e.g., negative or >100)
err_idx = np.random.choice(df.index, size=5, replace=False)
df.loc[err_idx, "MathScore"] = -5

# Shuffle
df = df.sample(frac=1, random_state=11).reset_index(drop=True)

df.to_csv("data/student_scores.csv", index=False)
print(f"Generated {len(df)} rows -> data/student_scores.csv")
