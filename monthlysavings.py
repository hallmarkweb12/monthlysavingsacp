import numpy as np
import matplotlib.pyplot as plt

months = np.arange(1,13)
reg_savings = 500*months
new_savings = 700*months

plt.plot(
    months,
    reg_savings,
    marker = "o",
    linestyle = "dashed",
    label="Regular savings:500 per month"
)

plt.plot(
    months,
    new_savings,
    marker = "D",
    linestyle = "solid",
    label = "Goal plan: 700 per month"
)

plt.fill_between(
    months,
    reg_savings,
    new_savings,
    alpha = 0.3,
    label="Savings Difference"
)

plt.title("Monthly Savings Progress")
plt.xlabel("Month")
plt.ylabel("Total Savings")

plt.xlim(1,12)
plt.ylim(0,9000)

plt.xticks(months)

plt.legend()
plt.show()