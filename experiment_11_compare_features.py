import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("students.csv")

colors = data["passed"].map({
    "no": "tomato",
    "yes": "seagreen",
})

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].scatter(data["attendance"], data["hours_studied"], c=colors)
axes[0].set_title("Attendance vs study hours")
axes[0].set_xlabel("Attendance")
axes[0].set_ylabel("Hours studied")

axes[1].scatter(data["attendance"], data["previous_score"], c=colors)
axes[1].set_title("Attendance vs previous score")
axes[1].set_xlabel("Attendance")
axes[1].set_ylabel("Previous score")

fig.suptitle("Student features colored by outcome")
fig.tight_layout()
plt.show()