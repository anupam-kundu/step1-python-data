import pandas as pd

from data_checks import summarize_data, show_label_counts

data = pd.read_csv("students.csv")

summarize_data(data)