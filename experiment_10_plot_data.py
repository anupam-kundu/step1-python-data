import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("students.csv")

colors = data["passed"].map({
    "no": "tomato",
    "yes": "seagreen",
})

plt.scatter(
    data["attendance"],
    data["hours_studied"],
    c=colors,
)

plt.xlabel("Attendance")
plt.ylabel("Hours studied")
plt.title("Students: attendance, study hours, and outcome")

plt.scatter([], [], color="tomato", label="Did not pass")
plt.scatter([], [], color="seagreen", label="Passed")
plt.legend()

plt.show()