import pandas as pd

from data_checks import show_label_counts

data = pd.read_csv("students.csv")

show_label_counts(data, "passed")