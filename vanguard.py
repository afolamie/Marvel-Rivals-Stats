from data import df
import pandas as pd
import matplotlib.pyplot as plt

vanguards = df[df["Class"] == "Vanguard"].copy()

#convert columns to numeric
for column in ["Hours", "Damage", "KOs"]:
    vanguards[column] = (
        vanguards[column]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    vanguards[column] = pd.to_numeric(
        vanguards[column],
        errors="coerce"
    )

print(vanguards[["Character", "Hours", "Damage", "KOs"]])
print(vanguards[["Hours", "Damage", "KOs"]].dtypes)

vanguards = vanguards.dropna(
    subset=["Hours", "Damage", "KOs"]
)
#calculate damage and elims per 10 minutes
vanguards = vanguards[vanguards["Hours"] > 0]

vanguards["Damage Per 10"] = (
    vanguards["Damage"] / (vanguards["Hours"] * 60)
) * 10

vanguards["Elims Per 10"] = (
    vanguards["KOs"] / (vanguards["Hours"] * 60)
) * 10

vanguards["Damage Per 10"] = (
    vanguards["Damage"] / (vanguards["Hours"] * 60)
) * 10

vanguards["Elims Per 10"] = (
    vanguards["KOs"] / (vanguards["Hours"] * 60)
) * 10

plt.figure(figsize=(10, 7))

plt.scatter(
    vanguards["Elims Per 10"],
    vanguards["Damage Per 10"]
)

for _, row in vanguards.iterrows():
    plt.annotate(
        row["Character"],
        (row["Elims Per 10"], row["Damage Per 10"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.xlabel("Eliminations Per 10 Minutes")
plt.ylabel("Damage Per 10 Minutes")
plt.title("Vanguard Damage vs Eliminations Per 10 Minutes")
plt.grid(True)

plt.tight_layout()
plt.show()

def per_10(values, hours):
    """Compute count per 10 minutes from totals and hours.

    values and hours are pandas Series. Returns Series with NaN where hours<=0 or inputs invalid.
    """
    # Ensure numeric
    vals = pd.to_numeric(values, errors="coerce")
    hrs = pd.to_numeric(hours, errors="coerce")
    # Avoid division by zero or negative hours
    valid = hrs > 0
    result = pd.Series(index=values.index, dtype="float64")
    result.loc[~valid] = pd.NA
    result.loc[valid] = (vals.loc[valid] / (hrs.loc[valid] * 60)) * 10
    return result


vanguards["Damage Per 10"] = per_10(vanguards["Damage"], vanguards["Hours"])
vanguards["Elims Per 10"] = per_10(vanguards["KOs"], vanguards["Hours"])
