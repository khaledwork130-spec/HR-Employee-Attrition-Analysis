import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("=" * 60)
print(
    "Q1: What is the total number of employees, and what is the percentage of those who left?"
)
print("=" * 60)
print(df["Attrition"].value_counts())
print("\nPercentage:")
print(df["Attrition"].value_counts(normalize=True) * 100)

print("\n" + "=" * 60)
print(
    "Q2: What is the average age of employees who left compared to those who stayed?"
)
print("=" * 60)
print(df.groupby("Attrition")["Age"].mean())

print("\n" + "=" * 60)
print("Q3: Which departments have the highest rate of employee attrition?")
print("=" * 60)
print(df[df["Attrition"] == "Yes"]["Department"].value_counts())

print("\n" + "=" * 60)
print(
    "Q4: Is there a difference in average monthly income between those who left and stayed?"
)
print("=" * 60)
print(df.groupby("Attrition")["MonthlyIncome"].mean())

print("\n" + "=" * 60)
print(
    "Q5: What is the relationship between years at the company and attrition?"
)
print("=" * 60)
print(df.groupby("Attrition")["YearsAtCompany"].mean())

print("\n" + "=" * 60)
print("Q6: Does frequent business travel affect employee attrition percentage?")
print("=" * 60)
print(
    pd.crosstab(df["BusinessTravel"], df["Attrition"], normalize="index") * 100
)

print("\n" + "=" * 60)
print(
    "Q7: How does job satisfaction level impact an employee's decision to leave?"
)
print("=" * 60)
print(df.groupby("JobSatisfaction")["Attrition"].value_counts())

print("\n" + "=" * 60)
print(
    "Q8: Does the number of years working under the current manager help reduce attrition?"
)
print("=" * 60)
print(df.groupby("Attrition")["YearsWithCurrManager"].mean())

# --- Visualizations (Questions 9 & 10) ---

# Q9: Bar Chart for Attrition by Department
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="Department", hue="Attrition", palette="Set2")
plt.title("Q9: Attrition Count by Department")
plt.xlabel("Department")
plt.ylabel("Employee Count")
plt.savefig("Attrition_by_Department.png", dpi=300, bbox_inches="tight")
plt.show()


# Q10: Box Plot for Monthly Income vs Attrition
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Attrition", y="MonthlyIncome", palette="coolwarm")
plt.title("Q10: Monthly Income Distribution by Attrition Status")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")
plt.savefig("Monthly_Income_vs_Attrition.png", dpi=300, bbox_inches="tight")
plt.show()
