def calculate_season(veins, jewelry, sun, contrast):
    warm = 0
    cool = 0
    bright = 0
    soft = 0

    # Veins
    if veins == "green":
        warm += 1
    else:
        cool += 1

    # Jewelry
    if jewelry == "gold":
        warm += 1
    else:
        cool += 1

    # Sun reaction
    if sun == "tan":
        warm += 1
    else:
        cool += 1

    # Contrast
    if contrast == "high":
        bright += 1
    else:
        soft += 1

    if warm > cool and bright > soft:
        return "Warm & Bright (Spring)"
    elif warm > cool and soft >= bright:
        return "Warm & Soft (Autumn)"
    elif cool > warm and bright > soft:
        return "Cool & Bright (Winter)"
    else:
        return "Cool & Soft (Summer)"
