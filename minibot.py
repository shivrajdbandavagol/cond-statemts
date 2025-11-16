#AI like decision system like Game Bot - pattern matching and complex checking 
state = {
    "enemy_distance": 7,
    "health": 35,
    "ammo": 0,
}

match state:
    case {"enemy_distance": d, "health": h, "ammo": a} if h < 40 and a == 0:
        print("Retreat and find ammo.")
    case {"enemy_distance": d, "health": h, "ammo": a} if d < 5 and a > 0:
        print("Attack enemy.")
    case {"enemy_distance": d} if d > 20:
        print("Patrol area.")
    case _:
        print("Hold position.")
