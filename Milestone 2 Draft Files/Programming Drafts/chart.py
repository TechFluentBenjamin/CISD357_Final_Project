# Chart developed by Tristen Garcia
# Included header information by Benjamin Hays
# PEP-8 Formatting by Benjamin Hays/ BlackMagicFormatter 

# =====================================
# birthmonth rbi chart
# =====================================

import matplotlib.pyplot as plt

# Approximate values read from the provided chart.
birthmonths = list(range(1, 13))
rbi = [
    139000,
    140000,
    154500,
    151000,
    135000,
    138000,
    146500,
    168500,
    142000,
    174000,
    161500,
    148000,
]

plt.figure(figsize=(14, 9))
plt.bar(birthmonths, rbi, color="steelblue", width=0.22)

plt.title("Sheet 3", loc="left", fontsize=22)
plt.xlabel("Birthmonth", fontsize=14)
plt.ylabel("Rbi", fontsize=14)

plt.xticks(birthmonths)
plt.yticks(
    range(0, 180001, 20000), [f"{value // 1000}K" for value in range(0, 180001, 20000)]
)
plt.ylim(0, 182000)
plt.grid(axis="both", color="#e6e6e6", linewidth=0.8)
plt.gca().set_axisbelow(True)

plt.tight_layout()
plt.show()

# =========================================
# rbi salary scatter
# =========================================


import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Load both datasets
batting = pd.read_csv("/Users/tristengarcia/Downloads/Batting.csv")

salaries = pd.read_csv("/Users/tristengarcia/Downloads/Salaries.csv")

# Clean column names
batting.columns = batting.columns.str.strip()
salaries.columns = salaries.columns.str.strip()

# Combine batting and salary information
df = pd.merge(
    batting, salaries, on=["playerID", "yearID", "teamID", "lgID"], how="inner"
)

# Select RBI and salary columns
df = df[["RBI", "salary"]].dropna()

# Convert columns to numeric
df["RBI"] = pd.to_numeric(df["RBI"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

df = df.dropna()

# Set X and Y values
x = df["RBI"]
y = df["salary"]

# Calculate linear regression
slope, intercept, r_value, p_value, std_err = linregress(x, y)

# Create scatter plot
plt.figure(figsize=(12, 8))

plt.scatter(x, y, facecolors="none", edgecolors="teal", alpha=0.6, s=90)

# Create regression line
plt.plot(x, slope * x + intercept, color="black", linewidth=2)

# Add chart labels
plt.title("Sheet 2", fontsize=18)
plt.xlabel("Rbi", fontsize=13)
plt.ylabel("Salary 2026", fontsize=13)

# Format salary axis
plt.ticklabel_format(axis="y", style="plain")
plt.gca().yaxis.set_major_formatter(
    plt.FuncFormatter(lambda value, _: f"{value/1e6:.0f}M")
)

# Regression equation
equation = (
    f"Salary 2026 = {slope:.0f}*Rbi + {intercept:.0f}\n"
    f"R-Squared: {r_value**2:.7f}\n"
    f"P-value: {p_value:.6f}"
)

plt.text(
    0.72,
    0.08,
    equation,
    transform=plt.gca().transAxes,
    fontsize=11,
    bbox=dict(facecolor="white", edgecolor="gray", boxstyle="square,pad=0.6"),
)

# Add grid
plt.grid(True, alpha=0.3)

plt.tight_layout()

# Save chart
plt.savefig("/Users/tristengarcia/Downloads/sheet2_scatter_plot.png", dpi=300)

# Display chart
plt.show()

print("Scatter plot created successfully!")
print("R-squared:", r_value**2)
print("P-value:", p_value)

# =======================================
# baseball average salary
# =======================================

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import os

plt.show()
# Approximate values read from the chart in 2026 dollars.
# Values are in millions of dollars.
years = [
    1985,
    1986,
    1987,
    1988,
    1989,
    1990,
    1991,
    1992,
    1993,
    1994,
    1995,
    1996,
    1997,
    1998,
    1999,
    2000,
    2001,
    2002,
    2003,
    2004,
    2005,
    2006,
    2007,
    2008,
    2009,
    2010,
    2011,
    2012,
    2013,
    2014,
    2015,
    2016,
    2017,
    2018,
    2019,
    2020,
    2021,
    2022,
    2023,
    2024,
]

average_salary_millions = [
    1.50,
    1.30,
    1.35,
    1.42,
    1.58,
    1.31,
    2.30,
    2.70,
    2.52,
    2.70,
    2.48,
    2.65,
    3.15,
    3.30,
    3.82,
    3.90,
    4.45,
    4.68,
    5.03,
    4.88,
    5.15,
    5.55,
    5.75,
    6.15,
    6.42,
    5.08,
    5.13,
    5.35,
    5.75,
    6.17,
    6.65,
    7.13,
    4.43,
    4.42,
    4.40,
    1.82,
    3.73,
    4.53,
    4.78,
    5.08,
]

# Convert millions to dollars for the y-axis.
average_salary = [value * 1_000_000 for value in average_salary_millions]

plt.figure(figsize=(14, 8))
plt.plot(years, average_salary, linewidth=2.5)

plt.title(
    "Average Yearly Salary of All Baseball Players 1984 - 2026\n" "(In 2026 currency)",
    fontsize=18,
    loc="left",
)
plt.xlabel("Yearid", fontsize=12, fontweight="bold")
plt.ylabel("Avg. Salary 2026", fontsize=12, fontweight="bold")

plt.xlim(1984, 2026)
plt.ylim(0, 7_500_000)
plt.xticks(range(1984, 2027, 2))
plt.yticks(range(0, 7_000_001, 1_000_000))

# Display y-axis values as 0M, 1M, 2M, etc.
plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value / 1_000_000:.0f}M")
)

plt.grid(True, alpha=0.2)
plt.tight_layout()
