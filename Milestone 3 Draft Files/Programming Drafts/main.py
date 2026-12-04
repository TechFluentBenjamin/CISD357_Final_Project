# Benjamin Hays
# W0018940
# CISP 357 - Introduction to Data Science
# Automatically runs all scripts in the corect order from /src

from ast import main
import os
import platform
import subprocess
import sys


def handle_readme():
    print(
        "\nThis script automatically runs all the necessary scripts in the correct order."
        "\n TBD..."
    )


def handle_download():
    if not os.path.exists("src/download.py"):
        print("\n“download.py was not found.”")
    else:
        subprocess.run([sys.executable, "src/download.py"])
        print("\n“Download complete. Please select the next option.”")


def handle_analyze():
    if not os.path.exists("src/analyze.py"):
        print("\n“Analyze.py was not found.”")
    else:
        subprocess.run([sys.executable, "src/analyze.py"])
        print("\n“Analysis complete. Please select the next option.”")


def handle_clean():
    if not os.path.exists("src/clean.py"):
        print("\nError: clean.py was not found.")
    else:
        subprocess.run([sys.executable, "src/clean.py"])
        print("\n“Successfully cleaned the files. Please select the next option.”")


def handle_summary():
    if not os.path.exists("src/summarystats.py"):
        print("\nError: summarystats.py was not found.")
    else:
        subprocess.run([sys.executable, "src/summarystats.py"])
        print(
            "\n“Successfully displayed the summary statistics. Please select the next option.”"
        )


def handle_group():
    if not os.path.exists("src/grouping.py"):
        print("\n“Grouping.py was not found.“")
    else:
        subprocess.run([sys.executable, "/src/grouping.py"])
        print("\n“Grouping complete. Please select the next option.”")


def handle_chart():
    if not os.path.exists("src/chart.py"):
        print("\nError: chart.py was not found.")
    else:
        subprocess.run([sys.executable, "src/chart.py"])
        print("\n“Successfully created the charts. Please select the next option.")


# Insert handling report here? To be deterned...


if __name__ == "__main__":
    handle_readme()
    handle_download()
    handle_analyze()
    handle_clean()
    handle_summary()
    handle_group()
    handle_chart()
