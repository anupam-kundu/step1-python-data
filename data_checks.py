def summarize_data(data):
    print("Shape:", data.shape)
    print("\nMissing values:")
    print(data.isna().sum())
    print("\nDuplicate rows:", data.duplicated().sum())


def show_label_counts(data, target_column):
    print(f"\nCounts for {target_column}:")
    print(data[target_column].value_counts())

    print(f"\nProportions for {target_column}:")
    print(data[target_column].value_counts(normalize=True).round(2))