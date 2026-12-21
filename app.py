def zone(postal, zones):
    if not postal.isascii() or not postal.isdecimal():
        return None
    for end in range(len(postal), 0, -1):
        if postal[:end] in zones:
            return zones[postal[:end]]
    return None
