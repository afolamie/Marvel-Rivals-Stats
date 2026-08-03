import pandas as pd
import matplotlib.pyplot as plt


def load_and_clean_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)

    integer_cols = [
        "Matches Played",
        "Wins",
        "KOs",
        "Assists",
        "Final Hits",
        "Damage",
        "Healing",
        "Damage Blocked",
    ]

    # Hours must remain a decimal
    df["Hours"] = pd.to_numeric(
        df["Hours"].astype(str).str.replace(",", "", regex=False),
        errors="coerce",
    )

    # Clean whole-number statistics
    for col in integer_cols:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(",", "", regex=False)
            .str.replace("%", "", regex=False)
        )

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce",
        ).round().astype("Int64")

    # Accuracy may contain percentage signs
    df["Accuracy"] = (
        df["Accuracy"]
        .astype(str)
        .str.replace("%", "", regex=False)
    )

    df["Accuracy"] = pd.to_numeric(
        df["Accuracy"],
        errors="coerce",
    )

    return df


def get_win_percentage(df: pd.DataFrame, character: str):
    row = df[df["Character"] == character]

    if row.empty:
        return "Character not found"

    wins = row["Wins"].iloc[0]
    matches = row["Matches Played"].iloc[0]

    if pd.isna(matches) or matches == 0:
        return 0.0

    return round((wins / matches) * 100, 2)


def calculate_vanguard_stats(df: pd.DataFrame) -> pd.DataFrame:
    vanguards = df[df["Class"] == "Vanguard"].copy()

    total_minutes = vanguards["Hours"] * 60

    vanguards["Damage Per 10"] = (
        vanguards["Damage"] / total_minutes
    ) * 10

    vanguards["KOs Per 10"] = (
        vanguards["KOs"] / total_minutes
    ) * 10

    vanguards["Damage Per 10"] = vanguards["Damage Per 10"].round(2)
    vanguards["KOs Per 10"] = vanguards["KOs Per 10"].round(2)

    return vanguards


def main() -> None:
    df = load_and_clean_data("Marvel Rivals Stats.csv")

    print(df.columns)

    vanguards = calculate_vanguard_stats(df)

    print(
        vanguards[
            [
                "Character",
                "Hours",
                "Damage",
                "KOs",
                "Damage Per 10",
                "KOs Per 10",
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()