# Charting Script by Tristen Garcia
# Direct copy and paste by Benjamin Hays
# Only change was running Black Formatter (option+shift+f) on entire code.
# November 29, 2026

# NULLED OUT SAVING AND DISPLAYING CHART IMAGES. ONLY PRINTING SUMMARY STATISTICS TO CONSOLE.

"""
Baseball Data Visualization Project

Includes:
1. Birth month RBI bar chart
2. RBI versus salary scatter plot with a NumPy regression line
3. Average yearly baseball salary line chart

The functions include defensive checks for missing files, missing columns,
empty datasets, invalid numeric values, and insufficient regression data.
"""

import math
import os
import random
import statistics
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

# CSV files should be in the same folder as this Python script.
# Change these names if your files have different names.
SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
BATTING_FILE = os.path.join(SCRIPT_FOLDER, "Batting.csv")
SALARY_FILE = os.path.join(SCRIPT_FOLDER, "Salaries.csv")


def savefig(filename):
    """Save the current chart as a PNG file."""
    plt.savefig(filename, dpi=300, bbox_inches="tight")


def print_basic_summary(label, values):
    """Print basic statistics when numeric values are available."""
    if values is None or len(values) == 0:
        print(f"{label}: no data available.")
        return

    numeric_values = pd.to_numeric(pd.Series(values), errors="coerce").dropna()
    if numeric_values.empty:
        print(f"{label}: no valid numeric data available.")
        return

    print(f"\\n{label} summary:")
    print(f"Count: {len(numeric_values)}")
    print(f"Minimum: {numeric_values.min():,.2f}")
    print(f"Maximum: {numeric_values.max():,.2f}")
    print(f"Average: {numeric_values.mean():,.2f}")


# ---------------------------------------------------------------------
# Chart 1: Birth month RBI
# ---------------------------------------------------------------------


def get_birthmonth_rbi_data():
    """Return birth months and approximate RBI totals from the source chart."""
    birthmonths = list(range(1, 13))
    rbi_totals = [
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

    if len(birthmonths) == 0 or len(rbi_totals) == 0:
        print("Warning: Birth month data is empty.")
        return [], []

    if len(birthmonths) != len(rbi_totals):
        print("Error: Birth month and RBI lists have different lengths.")
        return [], []

    return birthmonths, rbi_totals


def create_birthmonth_rbi_chart():
    """Create and display the birth month RBI bar chart."""
    birthmonths, rbi_totals = get_birthmonth_rbi_data()

    if len(birthmonths) == 0 or len(rbi_totals) == 0:
        return

    plt.figure(figsize=(14, 9))
    plt.bar(birthmonths, rbi_totals, color="steelblue", width=0.22)

    plt.title("Sheet 3", loc="left", fontsize=22)
    plt.xlabel("Birth Month", fontsize=14)
    plt.ylabel("RBI", fontsize=14)

    plt.xticks(birthmonths)
    y_ticks = list(range(0, 180001, 20000))
    plt.yticks(y_ticks, [f"{value // 1000}K" for value in y_ticks])
    plt.ylim(0, 182000)
    plt.grid(axis="both", color="#e6e6e6", linewidth=0.8)
    plt.gca().set_axisbelow(True)

    plt.tight_layout()
    #savefig("birthmonth_rbi_chart.png")
    #plt.show()
    #plt.close()

    print_basic_summary("Birth month RBI totals", rbi_totals)


# ---------------------------------------------------------------------
# Chart 2: RBI versus salary scatter plot and regression
# ---------------------------------------------------------------------


def prepare_rbi_salary_data(batting_file, salaries_file):
    """Load, validate, merge, and clean batting and salary datasets."""
    batting_columns = ["playerID", "yearID", "RBI"]
    salary_columns = ["playerID", "yearID", "salary"]

    if not os.path.isfile(batting_file):
        print(f"Error: Batting file was not found: {batting_file}")
        return None

    if not os.path.isfile(salaries_file):
        print(f"Error: Salaries file was not found: {salaries_file}")
        return None

    try:
        batting = pd.read_csv(batting_file)
        salaries = pd.read_csv(salaries_file)
    except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print(f"Error reading CSV files: {error}")
        return None

    for column in batting_columns:
        if column not in batting.columns:
            print(f"Error: Batting.csv is missing the column '{column}'.")
            return None

    for column in salary_columns:
        if column not in salaries.columns:
            print(f"Error: Salaries.csv is missing the column '{column}'.")
            return None

    merge_columns = ["playerID", "yearID"]
    if "teamID" in batting.columns and "teamID" in salaries.columns:
        merge_columns.append("teamID")
    if "lgID" in batting.columns and "lgID" in salaries.columns:
        merge_columns.append("lgID")

    try:
        merged = batting.merge(salaries, on=merge_columns, how="inner")
    except (KeyError, ValueError) as error:
        print(f"Error combining the datasets: {error}")
        return None

    if merged.empty:
        print("Warning: The batting and salary datasets had no matching rows.")
        return None

    if len(merged) < 2:
        print("Warning: At least two rows are needed for regression.")
        return None

    return merged[["RBI", "salary"]]


def calculate_linear_regression(x_values, y_values):
    """Calculate a regression line and R-squared using NumPy."""
    if x_values is None or y_values is None:
        return None

    if len(x_values) < 2 or len(y_values) < 2:
        print("Warning: Regression requires at least two data points.")
        return None

    if len(x_values) != len(y_values):
        print("Error: X and Y data must have the same number of values.")
        return None

    x_array = np.asarray(x_values, dtype=float)
    y_array = np.asarray(y_values, dtype=float)

    if not np.all(np.isfinite(x_array)) or not np.all(np.isfinite(y_array)):
        print("Warning: Regression data contains invalid values.")
        return None

    if np.all(x_array == x_array[0]):
        print("Warning: Regression cannot run when all RBI values are equal.")
        return None

    slope, intercept = np.polyfit(x_array, y_array, 1)
    predicted = slope * x_array + intercept

    total_variation = np.sum((y_array - np.mean(y_array)) ** 2)
    residual_variation = np.sum((y_array - predicted) ** 2)

    if math.isclose(float(total_variation), 0.0):
        r_squared = 0.0
    else:
        r_squared = 1 - (residual_variation / total_variation)

    correlation = np.corrcoef(x_array, y_array)[0, 1]
    if not np.isfinite(correlation):
        correlation = 0.0

    return slope, intercept, r_squared, correlation


def create_rbi_salary_scatter(
    batting_file, salaries_file, output_file="sheet2_scatter_plot.png"
):
    """Create a scatter plot comparing RBI and player salary."""
    dataframe = prepare_rbi_salary_data(batting_file, salaries_file)

    if dataframe is None or dataframe.empty:
        print("Scatter plot was not created because data is unavailable.")
        return

    x_values = dataframe["RBI"].to_numpy()
    y_values = dataframe["salary"].to_numpy()

    regression = calculate_linear_regression(x_values, y_values)

    if regression is None:
        print("Scatter plot was not created because regression failed.")
        return

    slope, intercept, r_squared, correlation = regression

    # Sort X values so the regression line displays in the correct order.
    sorted_indices = np.argsort(x_values)
    sorted_x = x_values[sorted_indices]
    regression_y = slope * sorted_x + intercept

    plt.figure(figsize=(12, 8))
    plt.scatter(
        x_values, y_values, facecolors="none", edgecolors="teal", alpha=0.6, s=90
    )

    plt.plot(sorted_x, regression_y, color="black", linewidth=2)

    plt.title("Sheet 2", fontsize=18)
    plt.xlabel("RBI", fontsize=13)
    plt.ylabel("Salary", fontsize=13)

    plt.ticklabel_format(axis="y", style="plain")
    plt.gca().yaxis.set_major_formatter(
        FuncFormatter(lambda value, _: f"{value / 1e6:.0f}M")
    )

    equation = (
        f"Salary = {slope:.0f} * RBI + {intercept:.0f}\n"
        f"R-squared: {r_squared:.7f}\n"
        f"Correlation: {correlation:.6f}"
    )

    plt.text(
        0.72,
        0.08,
        equation,
        transform=plt.gca().transAxes,
        fontsize=11,
        bbox={"facecolor": "white", "edgecolor": "gray", "boxstyle": "square,pad=0.6"},
    )

    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    savefig(output_file)

   # plt.show()
   # plt.close()

    print(f"Valid player records: {len(dataframe)}")
    print(f"R-squared: {r_squared:.7f}")
    print(f"Correlation: {correlation:.6f}")
    print_basic_summary("RBI", x_values.tolist())
    print_basic_summary("Salary", y_values.tolist())


# ---------------------------------------------------------------------
# Chart 3: Average yearly baseball salary
# ---------------------------------------------------------------------


def get_average_salary_data():
    """Return years and approximate average salaries in millions."""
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

    salary_millions = [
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

    if len(years) == 0 or len(salary_millions) == 0:
        print("Warning: Salary history data is empty.")
        return [], []

    if len(years) != len(salary_millions):
        print("Error: Year and salary lists have different lengths.")
        return [], []

    return years, salary_millions


def create_average_salary_chart():
    """Create and display the average yearly salary line chart."""
    years, salary_millions = get_average_salary_data()

    if len(years) == 0 or len(salary_millions) == 0:
        return

    average_salary = [value * 1_000_000 for value in salary_millions]

    plt.figure(figsize=(14, 8))
    plt.plot(years, average_salary, linewidth=2.5)

    plt.title(
        "Average Yearly Salary of Baseball Players 1985 - 2024\n" "(In 2026 currency)",
        fontsize=18,
        loc="left",
    )
    plt.xlabel("Year", fontsize=12, fontweight="bold")
    plt.ylabel("Average Salary", fontsize=12, fontweight="bold")

    plt.xlim(1984, 2026)
    plt.ylim(0, 7_500_000)
    plt.xticks(list(range(1984, 2027, 2)))
    plt.yticks(list(range(0, 7_000_001, 1_000_000)))

    plt.gca().yaxis.set_major_formatter(
        FuncFormatter(lambda value, position: f"{value / 1_000_000:.0f}M")
    )

    plt.grid(True, alpha=0.2)
    plt.tight_layout()
    savefig("baseball_average_salary.png")
   # plt.show()
   # plt.close()

    print_basic_summary("Average salary (millions)", salary_millions)


# ---------------------------------------------------------------------
# Main program: display all three charts
# ---------------------------------------------------------------------


def main():
    """Run the baseball charts."""
    create_birthmonth_rbi_chart()
    create_rbi_salary_scatter(BATTING_FILE, SALARY_FILE)
    create_average_salary_chart()


if __name__ == "__main__":
    main()
