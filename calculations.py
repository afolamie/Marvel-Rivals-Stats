from data import df
def damage_per_10(Damage, Hours):
    return Damage / (Hours * 60) * 10

def kos_per_10(KOs, Hours):
    return KOs / (Hours * 60) * 10

def healing_per_10(Healing, Hours):
    return Healing / (Hours * 60) * 10

def assists_per_10(Assists, Hours):
    return Assists / (Hours * 60) * 10

def wins_percentage(Wins, Matches_Played):
    return (Wins / Matches_Played) * 100

def damage_blocked_per_10(damage_blocked, hours):
    return damage_blocked / (hours * 60) * 10

def final_hits_per_10(final_hits, hours):
    return final_hits / (hours * 60) * 10