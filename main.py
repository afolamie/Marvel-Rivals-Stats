from vanguard import vanguards
from strategists import strategists
from duelists import duelists

from tables import (
    create_role_comparison_table,
    display_role_comparison,
)

from charts import plot_role_comparison


MINIMUM_HOURS = 3

# True displays everyone, including heroes under 3 hours.
# False uses the 3-hour minimum for the ranking.
COMPARE_ALL_HEROES = True


ROLE_CONFIGURATIONS = [
    {
        "role_name": "Vanguards",
        "role_df": vanguards,
        "metrics": [
            "Damage Blocked Per 10",
            "KOs Per 10",
            "Damage Per 10",
        ],
        "chart_file": "vanguard_comparison.png",
    },
    {
        "role_name": "Strategists",
        "role_df": strategists,
        "metrics": [
            "Healing Per 10",
            "Assists Per 10",
            "Final Hits Per 10",
        ],
        "chart_file": "strategist_comparison.png",
    },
    {
        "role_name": "Duelists",
        "role_df": duelists,
        "metrics": [
            "Damage Per 10",
            "Final Hits Per 10",
            "KOs Per 10",
        ],
        "chart_file": "duelist_comparison.png",
    },
]


def analyze_role(
    role_name,
    role_df,
    metrics,
    chart_file,
    minimum_hours,
):
    comparison_table = create_role_comparison_table(
        role_df=role_df,
        metrics=metrics,
        minimum_hours=minimum_hours,
    )

    display_role_comparison(
        title=f"{role_name.upper()} OVERALL COMPARISON",
        comparison_df=comparison_table,
        metrics=metrics,
    )

    plot_role_comparison(
        comparison_df=comparison_table,
        role_name=role_name,
        metrics=metrics,
        file_name=chart_file,
    )


def main():
    print("\nMARVEL RIVALS HERO ANALYSIS")

    if COMPARE_ALL_HEROES:
        minimum_hours = None
        print("Comparison Mode: All Heroes")
    else:
        minimum_hours = MINIMUM_HOURS
        print(
            f"Comparison Mode: Minimum "
            f"{MINIMUM_HOURS} Hours"
        )

    print(
        "Each role score uses three "
        "equally weighted metrics."
    )

    for configuration in ROLE_CONFIGURATIONS:
        analyze_role(
            role_name=configuration["role_name"],
            role_df=configuration["role_df"],
            metrics=configuration["metrics"],
            chart_file=configuration["chart_file"],
            minimum_hours=minimum_hours,
        )

    print("\nAnalysis complete.")
    print("Charts saved in charts_output.")


if __name__ == "__main__":
    main()