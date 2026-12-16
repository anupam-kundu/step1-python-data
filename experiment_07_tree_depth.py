import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

data = pd.read_csv("students.csv")

# Make a practice copy and add one deliberately conflicting example:
# low attendance, but the outcome is "yes".
practice_data = pd.concat(
    [
        data,
        pd.DataFrame([{
            "hours_studied": 2,
            "attendance": 50,
            "previous_score": 45,
            "passed": "yes",
        }]),
    ],
    ignore_index=True,
)

X = practice_data.drop(columns=["passed"])
y = practice_data["passed"]

for depth_limit in [1, 2, 3, 4]:
    model = DecisionTreeClassifier(
        max_depth=depth_limit,
        random_state=42,
    )
    model.fit(X, y)

    print(f"\nMax depth allowed: {depth_limit}")
    print("Actual depth:", model.get_depth())
    print(export_text(model, feature_names=list(X.columns)))