import pandas as pd

data = pd.read_csv("students.csv")

print("First five rows:")
print(data.head())

print("\nDataset shape (rows, columns):")
print(data.shape)

print("\nColumn names:")
print(data.columns)

print("\nColumn types and missing values:")
data.info()

print("\nSummary of numeric columns:")
print(data.describe())



print("\nMissing values per column:")
print(data.isna().sum())

print("\nDuplicate rows:")
print(data.duplicated().sum())

print("\nPass/fail counts:")
print(data["passed"].value_counts())

print("\nPass/fail proportions:")
print(data["passed"].value_counts(normalize=True))


print("\nAverage feature values by outcome:")
print(data.groupby("passed")[[
    "hours_studied",
    "attendance",
    "previous_score",
]].mean())


import matplotlib.pyplot as plt

data.groupby("passed")["hours_studied"].mean().plot(
    kind="bar",
    title="Average study hours by outcome",
    ylabel="Average hours studied",
    xlabel="Outcome",
)

# plt.tight_layout()
# plt.show()
