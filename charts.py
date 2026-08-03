from fileinput import filename
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
CHART_FOLDER = Path("charts_output")
minimum_hours = 3
def filter_by_minimum_hours(
    role_df: pd.DataFrame,
    minimum_hours: float = 3,
) -> pd.DataFrame:
    return role_df[role_df["Hours"] >= minimum_hours].copy()

def create_top_heroes_table(
    role_df: pd.DataFrame,
    metric: str,
    top_n: int = 5,
    minimum_hours: float = 3,
) -> pd.DataFrame:
    filtered_df = filter_by_minimum_hours(role_df, minimum_hours)
    top_heroes = filtered_df.nlargest(top_n, metric)
    return top_heroes[["Character", "Hours", metric]].copy()

def plot_top_heroes(
    role_df: pd.DataFrame,
    metric: str,
    title: str,
    top_n: int = 5,
    minimum_hours: float = 3,
) -> None:

    CHART_FOLDER.mkdir(exist_ok=True)

    chart_data = (
        role_df[role_df["Hours"] >= minimum_hours]
        .sort_values(metric, ascending=False)
        .head(top_n)
        .sort_values(metric)
    )

    if chart_data.empty:
        print(f"No heroes meet the {minimum_hours}-hour requirement.")
        return

    plt.figure(figsize=(10, 6))

    bars = plt.barh(
        chart_data["Character"],
        chart_data[metric],
    )

    plt.title(title)
    plt.xlabel(metric)
    plt.ylabel("Character")

    for bar in bars:
        value = bar.get_width()

        plt.text(
            value,
            bar.get_y() + bar.get_height() / 2,
            f" {value:.2f}",
            va="center",
        )

    plt.tight_layout()

    output_path = CHART_FOLDER / filename

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    print(f"Chart saved to: {output_path}")

    plt.show()
    plt.close()