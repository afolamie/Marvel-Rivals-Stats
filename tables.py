import pandas as pd


def create_role_comparison_table(
    role_df: pd.DataFrame,
    metrics: list[str],
    minimum_hours: float | None = None,
) -> pd.DataFrame:
    comparison_df = role_df.copy()

    if minimum_hours is not None:
        comparison_df = comparison_df[
            comparison_df["Hours"] >= minimum_hours
        ].copy()

    score_columns = []

    for metric in metrics:
        comparison_df[metric] = pd.to_numeric(
            comparison_df[metric],
            errors="coerce",
        ).fillna(0)

        minimum_value = comparison_df[metric].min()
        maximum_value = comparison_df[metric].max()

        score_column = f"{metric} Score"
        score_columns.append(score_column)

        if maximum_value == minimum_value:
            comparison_df[score_column] = 50.0
        else:
            comparison_df[score_column] = (
                (
                    comparison_df[metric] - minimum_value
                )
                / (
                    maximum_value - minimum_value
                )
                * 100
            ).round(2)

    comparison_df["Overall Score"] = (
        comparison_df[score_columns]
        .mean(axis=1)
        .round(2)
    )

    comparison_df["Role Rank"] = (
        comparison_df["Overall Score"]
        .rank(
            method="min",
            ascending=False,
        )
        .astype(int)
    )

    comparison_df = comparison_df.sort_values(
        ["Overall Score", "Hours"],
        ascending=[False, False],
    ).reset_index(drop=True)

    return comparison_df


def display_role_comparison(
    title: str,
    comparison_df: pd.DataFrame,
    metrics: list[str],
) -> None:
    display_columns = [
        "Role Rank",
        "Character",
        "Hours",
        *metrics,
        "Overall Score",
    ]

    print(f"\n{title}")
    print(
        comparison_df[display_columns]
        .round(2)
        .to_string(index=False)
    )