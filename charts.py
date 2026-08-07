from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# Saves charts inside the project regardless of where Python is run
PROJECT_FOLDER = Path(__file__).resolve().parent
CHART_FOLDER = PROJECT_FOLDER / "charts_output"


def plot_role_comparison(
    comparison_df: pd.DataFrame,
    role_name: str,
    metrics: list[str],
    file_name: str,
) -> None:
    """
    Creates a grouped horizontal bar chart comparing every hero
    using normalized metric scores and an overall role score.
    """

    CHART_FOLDER.mkdir(
        parents=True,
        exist_ok=True,
    )

    if comparison_df.empty:
        print(f"No data available for {role_name}.")
        return

    required_columns = [
        "Character",
        "Overall Score",
    ]

    required_columns.extend(
        f"{metric} Score"
        for metric in metrics
    )

    missing_columns = [
        column
        for column in required_columns
        if column not in comparison_df.columns
    ]

    if missing_columns:
        raise KeyError(
            f"Missing chart columns for {role_name}: "
            f"{missing_columns}"
        )

    # Lowest score begins at the bottom,
    # highest score appears at the top
    chart_data = comparison_df.sort_values(
        "Overall Score",
        ascending=True,
    ).copy()

    chart_height = max(
        7,
        len(chart_data) * 0.65,
    )

    figure, axis = plt.subplots(
        figsize=(14, chart_height),
    )

    y_positions = list(
        range(len(chart_data))
    )

    score_series = [
        (
            f"{metric} Score",
            metric,
        )
        for metric in metrics
    ]

    score_series.append(
        (
            "Overall Score",
            "Overall Score",
        )
    )

    number_of_series = len(score_series)
    total_group_height = 0.8
    bar_height = total_group_height / number_of_series

    colors = [
        "#4C78A8",
        "#F58518",
        "#54A24B",
        "#E45756",
    ]

    for series_index, (
        score_column,
        label,
    ) in enumerate(score_series):
        offset = (
            series_index
            - (number_of_series - 1) / 2
        ) * bar_height

        shifted_positions = [
            position + offset
            for position in y_positions
        ]

        bars = axis.barh(
            shifted_positions,
            chart_data[score_column],
            height=bar_height * 0.9,
            label=label,
            color=colors[
                series_index % len(colors)
            ],
        )

        # Display numbers on the overall-score bars
        if score_column == "Overall Score":
            for bar in bars:
                value = bar.get_width()

                axis.text(
                    value + 1,
                    bar.get_y()
                    + bar.get_height() / 2,
                    f"{value:.1f}",
                    va="center",
                    fontsize=8,
                )

    axis.set_yticks(y_positions)

    axis.set_yticklabels(
        chart_data["Character"],
        fontsize=9,
    )

    axis.set_xlim(0, 108)

    axis.set_xlabel(
        "Normalized Performance Score (0–100)"
    )

    axis.set_ylabel("Hero")

    axis.set_title(
        f"{role_name} Performance Comparison",
        fontsize=16,
        fontweight="bold",
        pad=15,
    )

    axis.grid(
        axis="x",
        linestyle="--",
        alpha=0.3,
    )

    axis.set_axisbelow(True)

    axis.legend(
        title="Performance Metric",
        loc="lower right",
    )

    figure.text(
        0.5,
        0.01,
        (
            "Each metric is normalized within the role. "
            "Overall Score is the average of the three metric scores."
        ),
        ha="center",
        fontsize=9,
        color="dimgray",
    )

    plt.tight_layout(
        rect=(0, 0.04, 1, 1)
    )

    output_path = CHART_FOLDER / file_name

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(figure)

    print(f"Chart saved to: {output_path}")