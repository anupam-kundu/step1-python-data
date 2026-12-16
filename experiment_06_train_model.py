import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("students.csv")

# Inputs the model can use, and answers it should learn from.
X = data.drop(columns=["passed"])
y = data["passed"]

# Hold aside 2 rows; use the other 6 for learning.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y,
)

# Create a small decision tree and let it learn from the training rows.
model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X_train, y_train)


from sklearn.tree import export_text
print("Actual tree depth:", model.get_depth())
print("Number of leaves:", model.get_n_leaves())
print(export_text(model, feature_names=list(X.columns)))


# Ask it to predict outcomes for the held-aside rows.
predictions = model.predict(X_test)

results = X_test.copy()
results["actual_outcome"] = y_test
results["predicted_outcome"] = predictions

print(results.sort_index())