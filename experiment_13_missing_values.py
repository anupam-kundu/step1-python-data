import pandas as pd

data = pd.read_csv("students_messy.csv")

print("Missing values per column:")
print(data.isna().sum())

print("\nRows that contain missing values:")
print(data[data.isna().any(axis=1)])

# Make a cleaned copy, leaving the loaded data unchanged.
cleaned_data = data.copy()

# Fill numeric blanks with the median of their column.
for column in ["attendance", "previous_score"]:
    median_value = cleaned_data[column].median()
    cleaned_data[column] = cleaned_data[column].fillna(median_value)

print("\nMissing values after filling:")
print(cleaned_data.isna().sum())

print("\nCleaned data:")
print(cleaned_data)