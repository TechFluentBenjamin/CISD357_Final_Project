# Summary Stats code by Benjamin Hays
# W0018940
# To be used to complete Table 4-1
# Analayzes salary_adjusted.csv and batting_clean.csv, and places information in a .CSV file, "analysis_summary.csv"
# Automatically opens the file
# November 23, 2026
# Removed automatic opening of the file. display information on the terminal instead.  

import os
import platform
import subprocess
import pandas as pd


def get_processed_dir():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    return os.path.join(project_root, "data", "processed")


# Performs analysis on the two files
def analyze_csv_files(file_list, processed_dir, auto_open=True):
    all_summaries = []

    for file_name in file_list:
        file_path = os.path.join(processed_dir, file_name)
        if not os.path.exists(file_path):
            print(f"Warning: {file_path} not found. Skipping.")
            continue

        df = pd.read_csv(file_path)
        df.columns = df.columns.str.strip()

        # Exclude yearID. Not case sensitive. YearID does not need to be analyzed.
        cols_to_drop = [c for c in df.columns if c.lower() == "yearid"]
        if cols_to_drop:
            df = df.drop(columns=cols_to_drop)

        summary = df.describe().T
        summary.index.name = "Attribute Name"
        summary["Source File"] = file_name
        all_summaries.append(summary)

    if not all_summaries:
        return pd.DataFrame(), None

    final_report = pd.concat(all_summaries, axis=0)

    # Change names of columns based on assignment requirements.
    final_report = final_report.rename(
        columns={
            "count": "Valid Count",
            "mean": "Mean",
            "std": "Std Deviation",
            "min": "Min",
            "50%": "Median",
            "25%": "25th Percentile",
            "75%": "75th Percentile",
            "max": "Max",
        }
    )

    # Compute IQR while 75th and 25th Percentile are still numeric
    final_report["IQR"] = (
        final_report["75th Percentile"] - final_report["25th Percentile"]
    )

    iqr_series = final_report.pop("IQR")
    source_col_index = final_report.columns.get_loc("Source File")
    final_report.insert(source_col_index, "IQR", iqr_series)

    final_report["Valid Count"] = final_report["Valid Count"].astype(int)
    float_cols = [
        "Mean",
        "Min",
        "Median",
        "25th Percentile",
        "75th Percentile",
        "IQR",
        "Max",
        "Std Deviation",
    ]

    final_report[float_cols] = final_report[float_cols].astype(object)

    def format_row(row):
        is_salary = "salary" in str(row["Source File"]).lower()
        for col in float_cols:
            if col in row and pd.notnull(row[col]):
                val = float(row[col])
                row[col] = f"${val:,.2f}" if is_salary else f"{val:.2f}"
        return row

    final_report = final_report.apply(format_row, axis=1)
    final_report = final_report.sort_values(by=["Source File", "Attribute Name"])

    output_filename = os.path.join(processed_dir, "analysis_summary.csv")
    final_report.to_csv(output_filename, index=True)

    if auto_open:
        open_file(output_filename)

    return final_report, output_filename


def find_iqr_outliers(df, column):
    series = pd.to_numeric(df[column], errors="coerce").dropna()
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = df.loc[
        (pd.to_numeric(df[column], errors="coerce") < lower_bound)
        | (pd.to_numeric(df[column], errors="coerce") > upper_bound)
    ]

    return {
        "q1": q1,
        "q3": q3,
        "iqr": iqr,
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
        "count": len(outliers),
        "rows": outliers,
    }


# Let's automatically open the file as well.
# I started coding for Linux. Gave up. I Don't know what default app opens it.


#def open_file(filepath):
#    system = platform.system()
#    try:
#        print(f"Attempting to open {filepath}...")
#        if system == "Windows":
##            subprocess.run(["notepad.exe", filepath])
#        elif system == "Darwin":
#            subprocess.run(["open", filepath])
#    # elif system == "Linux":
##    # I'm not fmailiar enough with Linux, and honestly I don't have time to figure out what app opens .CSV in Linux.
#   except Exception as e:
#        print(f"Could not open file automatically: {e}")


# main
if __name__ == "__main__":
    target_files = ["batting_clean.csv", "salary_adjusted.csv"]
    processed_dir = get_processed_dir()
    print(f"Starting analysis from '{processed_dir}' (excluding yearID)...\n")

    report, output_file = analyze_csv_files(
        target_files, processed_dir=processed_dir, auto_open=True
    )

    if not report.empty:
        print("--- Statistical Analysis Report ---")
        print(report)
        print(f"\nSummary saved to '{output_file}'")
    else:
        print("No data was processed.")
