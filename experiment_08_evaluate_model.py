import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

data = pd.read_csv("students.csv")

X = data.drop(columns=["passed"])
y = data["passed"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y,
)

model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Actual outcomes:   ", y_test.tolist())
print("Predicted outcomes:", predictions.tolist())

accuracy = accuracy_score(y_test, predictions)
print("\nAccuracy:", accuracy)

print("\nConfusion matrix:")
print(confusion_matrix(y_test, predictions, labels=["no", "yes"]))
