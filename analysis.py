"""
analysis.py
-----------
Student Exam Performance Analysis
Author: Subhangini Padhi

Analyzes student exam score data to find average performance by subject,
pass/fail rates, top/bottom performers, and the relationship between
study hours and scores.

Wrapped inside a StudentPerformanceAnalyzer class (Object-Oriented
Programming) - same structure as the Retail Sales project.

Run with:  python analysis.py
Output:    prints insights to the console AND saves 3 charts into output/
"""

import pandas as pd
import matplotlib.pyplot as plt

PASS_MARK = 40


class StudentPerformanceAnalyzer:
    """
    Takes a raw student scores CSV and provides methods to clean it
    and pull out performance insights.
    """

    def __init__(self, csv_path: str):
        self.raw_path = csv_path
        self.df = pd.read_csv(csv_path)
        self.cleaned = False

    # ------------------------------------------------------------------
    # 1. DATA CLEANING
    # ------------------------------------------------------------------
    def clean_data(self):
        """
        Cleans the raw dataset:
        - removes duplicate rows
        - drops rows with missing StudyHours (needed for the study-hours
          vs score analysis)
        - fills missing Gender with 'Unknown' (still useful for other analysis)
        - removes rows with impossible scores (negative or above 100)
        - adds an Average and Result (Pass/Fail) column
        """
        before = len(self.df)

        self.df = self.df.drop_duplicates()
        self.df = self.df.dropna(subset=["StudyHours"])
        self.df["Gender"] = self.df["Gender"].fillna("Unknown")

        for col in ["MathScore", "ScienceScore", "EnglishScore"]:
            self.df = self.df[(self.df[col] >= 0) & (self.df[col] <= 100)]

        self.df["Average"] = self.df[["MathScore", "ScienceScore", "EnglishScore"]].mean(axis=1)
        self.df["Result"] = self.df["Average"].apply(lambda x: "Pass" if x >= PASS_MARK else "Fail")

        after = len(self.df)
        self.cleaned = True
        print(f"[clean_data] Rows before cleaning: {before} | after cleaning: {after} "
              f"({before - after} rows removed)")
        return self.df

    def _check_cleaned(self):
        if not self.cleaned:
            raise RuntimeError("Call clean_data() before running analysis methods.")

    # ------------------------------------------------------------------
    # 2. ANALYSIS METHODS
    # ------------------------------------------------------------------
    def subject_averages(self):
        """Average score per subject across all students."""
        self._check_cleaned()
        return self.df[["MathScore", "ScienceScore", "EnglishScore"]].mean()

    def pass_fail_rate(self):
        """Count and percentage of students who passed vs failed."""
        self._check_cleaned()
        counts = self.df["Result"].value_counts()
        percentages = self.df["Result"].value_counts(normalize=True) * 100
        return counts, percentages

    def top_students(self, n=5):
        """Top N students by average score."""
        self._check_cleaned()
        return self.df.sort_values("Average", ascending=False)[
            ["StudentID", "Average"]
        ].head(n)

    def group_performance(self):
        """Average score by Group (A/B/C/D)."""
        self._check_cleaned()
        return self.df.groupby("Group")["Average"].mean().sort_values(ascending=False)

    def study_hours_correlation(self):
        """Correlation between study hours and average score."""
        self._check_cleaned()
        return self.df["StudyHours"].corr(self.df["Average"])

    # ------------------------------------------------------------------
    # 3. VISUALIZATIONS
    # ------------------------------------------------------------------
    def plot_subject_averages(self, save_path="output/subject_averages.png"):
        avgs = self.subject_averages()
        plt.figure(figsize=(7, 5))
        plt.bar(avgs.index, avgs.values, color="#2E75B6")
        plt.title("Average Score by Subject")
        plt.ylabel("Average Score")
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()
        print(f"[plot_subject_averages] Saved -> {save_path}")

    def plot_pass_fail(self, save_path="output/pass_fail_rate.png"):
        counts, _ = self.pass_fail_rate()
        plt.figure(figsize=(6, 6))
        plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
                colors=["#2E75B6", "#C0504D"], startangle=90)
        plt.title("Pass / Fail Rate")
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()
        print(f"[plot_pass_fail] Saved -> {save_path}")

    def plot_study_hours_vs_score(self, save_path="output/study_hours_vs_score.png"):
        self._check_cleaned()
        plt.figure(figsize=(8, 5))
        plt.scatter(self.df["StudyHours"], self.df["Average"], alpha=0.5, color="#1F3864")
        plt.title("Study Hours vs Average Score")
        plt.xlabel("Study Hours")
        plt.ylabel("Average Score")
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()
        print(f"[plot_study_hours_vs_score] Saved -> {save_path}")


# ==========================================================================
# MAIN - runs the full analysis end-to-end
# ==========================================================================
if __name__ == "__main__":
    analyzer = StudentPerformanceAnalyzer("data/student_scores.csv")
    analyzer.clean_data()

    print("\n=== Average Score by Subject ===")
    print(analyzer.subject_averages())

    counts, percentages = analyzer.pass_fail_rate()
    print("\n=== Pass/Fail Counts ===")
    print(counts)
    print("\n=== Pass/Fail Percentages ===")
    print(percentages.round(2))

    print("\n=== Top 5 Students ===")
    print(analyzer.top_students(5))

    print("\n=== Average Score by Group ===")
    print(analyzer.group_performance())

    corr = analyzer.study_hours_correlation()
    print(f"\n=== Correlation: Study Hours vs Average Score ===\n{corr:.2f}")

    analyzer.plot_subject_averages()
    analyzer.plot_pass_fail()
    analyzer.plot_study_hours_vs_score()

    print("\nDone. Check the output/ folder for saved charts.")
