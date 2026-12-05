from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd
import seaborn as sns

# Paths for files

INPUT_DIR = Path("data/processed")
OUTPUT_DIR = Path("output")


# Function to load data from CSV files
def load_data(
    salary_path: Path = INPUT_DIR / "salary_adjusted.csv",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    salary = pd.read_csv(salary_path)
    return salary


# My chart - box plot!
def plot_box_plot(
    salary: pd.DataFrame,
    year_col: str = "year_id",
    output_path: Path = OUTPUT_DIR / "chart4.png",
) -> None:
    df = salary.copy()
    df[year_col] = pd.to_numeric(df[year_col], errors="coerce")
    df["salary_2026"] = pd.to_numeric(df["salary_2026"], errors="coerce")
    df = df.dropna(subset=[year_col, "salary_2026"]).copy()

    decade_start = (df[year_col].astype(int) // 10) * 10
    df["decade"] = decade_start.astype(str) + "s"

    decade_order = sorted(df["decade"].unique(), key=lambda d: int(d[:-1]))

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(
        data=df,
        x="decade",
        y="salary_2026",
        order=decade_order,
        color="#0000FF",
        boxprops=dict(edgecolor="#000000", linewidth=1.2),
        whiskerprops=dict(color="#000000", linewidth=1.2),
        capprops=dict(color="#000000", linewidth=1.2),
        medianprops=dict(color="#FF0000", linewidth=2),
        flierprops=dict(
            marker="o",
            markerfacecolor="#0000FF",
            markeredgecolor="#0000FF",
            markersize=4,
            alpha=0.75,
        ),
        ax=ax,
    )
    medians = df.groupby("decade")["salary_2026"].median().reindex(decade_order)

    for idx, med in enumerate(medians):
        ax.text(
            idx,
            med,
            f"${med / 1e5:,.1f}K",
            ha="center",
            va="bottom",
            fontsize=6.5,
            fontweight="normal",
            color="white",
        )

    ax.set_title("2026 Average Salary by Decade")
    ax.set_xlabel("Decade")
    ax.set_ylabel("Salary (in $100,000s)")
    ax.tick_params(axis="x", rotation=45)

    # Format tick labels as multiples of $100,000 (e.g., 500000 -> "$500K")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda val, _: f"${val / 1e5:,.0f}K"))

    fig.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close(fig)


# main function to load data and plot the box plot
def main():
    salary = load_data()
    plot_box_plot(salary, year_col="yearid", output_path=OUTPUT_DIR / "chart4.png")


# main guard
if __name__ == "__main__":
    main()
