from data import df
from calculations import (
    damage_per_10,
    damage_blocked_per_10,
    kos_per_10,
    assists_per_10,
    wins_percentage,
)


vanguards = df[df["Class"] == "Vanguard"].copy()

vanguards["Damage Per 10"] = damage_per_10(
    vanguards["Damage"],
    vanguards["Hours"],
)

vanguards["Damage Blocked Per 10"] = damage_blocked_per_10(
    vanguards["Damage Blocked"],
    vanguards["Hours"],
)

vanguards["KOs Per 10"] = kos_per_10(
    vanguards["KOs"],
    vanguards["Hours"],
)

vanguards["Assists Per 10"] = assists_per_10(
    vanguards["Assists"],
    vanguards["Hours"],
)

vanguards["Win Percentage"] = wins_percentage(
    vanguards["Wins"],
    vanguards["Matches Played"],
)