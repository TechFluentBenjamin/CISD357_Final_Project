# Benjamin Hays
# W0018940
# CISP 357 - Introduction to Data Science
# Automatically runs all scripts in the corect order from /src

import os
import subprocess
import sys


def handle_download():
    if not os.path.exists("src/download.py"):
        print("\n“download.py was not found.”")
    else:
        subprocess.run([sys.executable, "src/download.py"])
        print("\n“Download successful.”")

def handle_analyze():
    if not os.path.exists("src/analyze.py"):
        print("\n“Analyze.py was not found.”")
    else:
        subprocess.run([sys.executable, "src/analyze.py"])
        print("\n“Analysis succcessful.”")

def handle_clean():
    if not os.path.exists("src/clean.py"):
        print("\nError: clean.py was not found.")
    else:
        subprocess.run([sys.executable, "src/clean.py"])
        print("\n“Successfully cleaned the files.”")

def handle_summary():
    if not os.path.exists("src/summarystats.py"):
        print("\nError: summarystats.py was not found.")
    else:
        subprocess.run([sys.executable, "src/summarystats.py"])
        print("\n“Successfully displayed the summary statistics.”")

def handle_group():
    if not os.path.exists("src/grouping.py"):
        print("\n“Grouping.py was not found.“")
    else:
        subprocess.run([sys.executable, "/src/grouping.py"])
        print("\n“Grouping complete.”")

def handle_chart():
    if not os.path.exists("src/chart.py"):
        print("\nError: chart.py was not found.")
    else:
        subprocess.run([sys.executable, "src/chart.py"])
        print("\n“Successfully created the charts.”")

#def handle_benjamin_chart():
#    if not os.path.exists("src/benjamin_chart.py"):
#        print("\nError: benjamin_chart.py was not found.")
#    else:
#        subprocess.run([sys.executable, "src/benjamin_chart.py"])      

# Insert handling report here? To be deterned...

if __name__ == "__main__":
    handle_download()
    handle_analyze()
    handle_clean()
    handle_summary()
    handle_group()
    handle_chart()