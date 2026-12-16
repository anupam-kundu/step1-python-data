def split_features_target(data, target_column):
    features = data.drop(columns=[target_column])
    target = data[target_column]

    return features, target