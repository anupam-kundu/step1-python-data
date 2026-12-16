import pandas as pd
from sklearn.model_selection import train_test_split

data = pd.read_csv("students.csv")

# Separate the input columns from the answer column.
X = data.drop(columns=["passed"])
y = data["passed"]

# Split inputs and answers together, so each row stays matched.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y,
)

print("TRAINING ROWS")
print(X_train.join(y_train).sort_index())

print("\nTEST ROWS — held aside")
print(X_test.join(y_test).sort_index())

print("\nRow counts:")
print("Training:", len(X_train))
print("Test:", len(X_test))