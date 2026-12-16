import pandas as pd

data = pd.read_csv("students.csv")

summary = data.groupby("passed").agg(
    student_count=("passed", "size"),
    average_hours=("hours_studied", "mean"),
    average_attendance=("attendance", "mean"),
    average_previous_score=("previous_score", "mean"),
)

print(summary.round(1))


print("\nStudents who passed with attendance >= 80:")
passed_high_attendance = data[
    (data["passed"] == "yes") & (data["attendance"] >= 80)
]
print(passed_high_attendance)