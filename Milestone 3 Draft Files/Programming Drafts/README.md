# README

This is a multi-script program developed by Tristen Garcia and Benjamin Hays for Professor Fisher's CISD 357 class, Introduction to Data Analysis, at Sacramento City College for the Fall, 2026 term to analyze two research questions relating to baseball. The script language is Python.


## PURPOSE

This script's purpose is to identify if there is a connection between the salary of players to the number of runs batted in (“RBI”) for 2024, ignoring league rule differences. The second question explored was the connection between RBIs and player’s birth month. To minimize data noise, only retired players will be analyzed for this question, and rule differences between leagues will be ignored. 

## TO USE

To use this code, clone the repository to your computer using Git, and run the `main.py` script using Python3 which calls up other scripts in the `scr` folder. `batting.csv`, `people.csv` and `salary.csv` will be downloaded from a third-party Git to the data/raw folder, and the `batting_clean.csv`, `people_clean.csv`, and `salary_adjusted.csv` will be generated in the data/processed folder. The script will then generate four charts, `chart1.png`, `chart2.png`, `chart3.png`, and `chart4.png` in the output folder. A document, `final_report.pdf`, is found in the root directory written by Tristen Garcia and Benjamin Hays providing a narrative on what was discovered.

This script assumes the following packages are installed:
pandas
seaborn
matplotlib
numpy 
scipy

To install any missing package(s), use the following command in the terminal window:

`python3 -m pip install [package name]` 


## CREDIT
The following scripts were developed, coded, and designed as relevant by Tristen Garcia (organized by script alphabetic name):
analyze.py
chart.py

The following scripts were developed, coded, and designed as relevant by Benjamin Hays (organized by script alphabetic name):
benjamin_chart.py
main.py
clean_test.py
clean.py
download.py
grouping.py
summarystats.py

In the final_report.pdf file, located in the root of this folder, the following sections were written by Tristen Garcia:
Section 3: Quantitative Analysis & Advanced 
Section 4: Publication-Quality Data Visualizations
Section 5: Hypothesis 2 analysis

In the final_report.pdf file, located in the root of this folder, the following sections were written by Benjamin Hays:
Section 1: Executive Summary & Project Context
Section 2: Data Audit & Final Cleaning Methodology
Section 5: Hypothesis 1 analysis
Section 6: Domain Implications, Dataset Limitations, & Conclusion

Each part was written independently and credit should be given as relevant. 

## LEGAL
This script uses open data the authors believe is in public domain or in a public domain-like license. This script uses historical baseball data, captured by Major League Baseball, which the author’s believe is in public domain. 

For questions or feedback about this collection of scripts, or to alert the authors about potential copyright infringement, please contact Benjamin Hays at W0018940@apps.losrios.edu .
