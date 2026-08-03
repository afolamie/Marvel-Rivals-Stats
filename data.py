import pandas as pd

df = pd.read_csv("Marvel Rivals Stats.csv")
import pandas as pd


df = pd.read_csv("Marvel Rivals Stats.csv")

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
df["Hours"] = (
    df["Hours"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["Hours"] = pd.to_numeric(
    df["Hours"],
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

    df[col] = (
        pd.to_numeric(df[col], errors="coerce")
        .round()
        .astype("Int64")
    )

# Clean Accuracy separately
df["Accuracy"] = (
    df["Accuracy"]
    .astype(str)
    .str.replace("%", "", regex=False)
)

df["Accuracy"] = pd.to_numeric(
    df["Accuracy"],
    errors="coerce",
)