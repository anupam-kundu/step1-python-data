import pandas as pd

from prepare_data import split_features_target

data = pd.read_csv("students.csv")

features, target = split_features_target(data, "passed")

target_encoded = target.map({
    "no": 0,
    "yes": 1,
})

print("Original labels:")
print(target.tolist())

print("\nEncoded labels:")
print(target_encoded.tolist())

print("\nFeature table:")
print(features.head())

print("\nTarget data type:", target_encoded.dtype)

print("\nMissing values after encoding:", target_encoded.isna().sum())
