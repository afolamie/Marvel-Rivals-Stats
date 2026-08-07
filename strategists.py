from data import df
from calculations import (
    damage_per_10,
    kos_per_10,
    healing_per_10,
    assists_per_10,
    final_hits_per_10,
    wins_percentage,
)


strategists = df[df["Class"] == "Strategist"].copy()

strategists["Damage Per 10"] = damage_per_10(
    strategists["Damage"],
    strategists["Hours"],
)
strategists["Final Hits Per 10"] = final_hits_per_10(
    strategists["Final Hits"],
    strategists["Hours"],
)

strategists["KOs Per 10"] = kos_per_10(
    strategists["KOs"],
    strategists["Hours"],
)

strategists["Healing Per 10"] = healing_per_10(
    strategists["Healing"],
    strategists["Hours"],
)

strategists["Assists Per 10"] = assists_per_10(
    strategists["Assists"],
    strategists["Hours"],
)

strategists["Win Percentage"] = wins_percentage(
    strategists["Wins"],
    strategists["Matches Played"],
)

strategist_columns = [
    "Character",
    "Hours",
    "Matches Played",
    "Wins",
    "Win Percentage",
    "Damage Per 10",
    "KOs Per 10",
    "Healing Per 10",
    "Assists Per 10",
    "Accuracy",
]

strategists[strategist_columns] = strategists[strategist_columns].round(2)

print(strategists[strategist_columns].to_string(index=False))