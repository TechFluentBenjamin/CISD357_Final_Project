# README

This is a multi-script program developed by Tristen Garcia and Benjamin Hays for Professor Fisher's CISD 357 class, Introduction to Data Analysis to analyze two research questions relating to baseball. 


## PURPOSE

This script's purpose is to identify if there is a connection between the salary of players to the number of runs batted in (“RBI”) for 2024, ignoring league rule differences. The second question explored was the connection between RBIs and player’s birth month. To minimize data noise, only retired players will be analyzed for this question, and rule differences between leagues will be ignored. 

## TO USE

To use this code, clone the repository to your computer using Git, and run the `main.py` script which calls up other scripts in the `scr` folder. `batting.csv`, `people.csv` and `salary.csv` will be downloaded from a third-party Git to the data/raw folder, and the `batting_clean.csv`, `people_clean.csv`, and `salary_adjusted.csv` will be generated in the data/processed folder. The script will then generate four charts, called `chart1.png`, `chart2.png`, `chart3.png`, and `chart4.png` in the output folder. A document, `final_report.pdf`, is found in the root directory written by Tristen Garcia and Benjamin Hays that provides a narrative on what was discovered.

## LEGAL
This script uses open data the authors believe is in public domain or in a public domain-like license. This script uses historical baseball data, captured by Major League Baseball, which the author’s believe is in public domain. 

For questions or feedback about this collection of scripts, or to alert the authors about potential copyright infringement, please contact Benjamin Hays at W0018940@apps.losrios.edu .
