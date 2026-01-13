import pandas as pd
import matplotlib

matplotlib.use("Agg")  # IMPORTANT FIX
import matplotlib.pyplot as plt

# Read CSV
data = pd.read_csv("expenses.csv")

print(data)

# Total expense
total_expense = data["amount"].sum()
print("\n💰 Total Expense:", total_expense)

# Category-wise expense
category_expense = data.groupby("category")["amount"].sum()
print("\n📦 Expense by Category:")
print(category_expense)

# Bar Chart
category_expense.plot(kind="bar")
plt.title("Expense by Category")
plt.xlabel("Category")
plt.ylabel("Amount Spent")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# Pie Chart
category_expense.plot(kind="pie", autopct="%1.1f%%")
plt.title("Expense Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.close()

print("\n✅ Charts saved as bar_chart.png and pie_chart.png")
