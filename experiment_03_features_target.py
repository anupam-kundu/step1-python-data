import pandas as pd

from prepare_data import split_features_target

data = pd.read_csv("students.csv")

features, target = split_features_target(data, "passed")

print("Features:")
print(features.head())

print("\nTarget:")
print(target.head())

print("\nFeature shape:", features.shape)
print("Target shape:", target.shape)