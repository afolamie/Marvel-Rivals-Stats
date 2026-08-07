from data import df
from calculations import (
    damage_per_10,
    kos_per_10,
    assists_per_10,
    final_hits_per_10,
    wins_percentage,
)


duelists = df[df["Class"] == "Duelist"].copy()

duelists["Damage Per 10"] = damage_per_10(
    duelists["Damage"],
    duelists["Hours"],
)
duelists["Final Hits Per 10"] = final_hits_per_10(
    duelists["Final Hits"],
    duelists["Hours"],
)

duelists["KOs Per 10"] = kos_per_10(
    duelists["KOs"],
    duelists["Hours"],
)

duelists["Assists Per 10"] = assists_per_10(
    duelists["Assists"],
    duelists["Hours"],
)

duelists["Win Percentage"] = wins_percentage(
    duelists["Wins"],
    duelists["Matches Played"],
)

duelist_columns = [
    "Character",
    "Hours",
    "Matches Played",
    "Wins",
    "Win Percentage",
    "Damage Per 10",
    "KOs Per 10",
    "Assists Per 10",
    "Final Hits",
    "Accuracy",
]

duelists[duelist_columns] = duelists[duelist_columns].round(2)

print(duelists[duelist_columns].to_string(index=False))