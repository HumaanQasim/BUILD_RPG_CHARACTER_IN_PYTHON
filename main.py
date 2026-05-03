def create_character(name, strength, intelligence, charisma):
    # ---- Name validation ----
    if not isinstance(name, str):
        return "The character name should be a string."
    
    if name == "":
        return "The character should have a name."
    
    if len(name) > 10:
        return "The character name is too long."
    
    if " " in name:
        return "The character name should not contain spaces."
    
    # ---- Stats validation ----
    stats = [strength, intelligence, charisma]
    
    for stat in stats:
        if not isinstance(stat, int):
            return "All stats should be integers."
    
    for stat in stats:
        if stat < 1:
            return "All stats should be no less than 1."
    
    for stat in stats:
        if stat > 4:
            return "All stats should be no more than 4."
    
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points."
    
    # ---- Output ----
    str_line = "STR " + "●" * strength + "○" * (10 - strength)
    int_line = "INT " + "●" * intelligence + "○" * (10 - intelligence)
    cha_line = "CHA " + "●" * charisma + "○" * (10 - charisma)
    
    return name + "\n" + str_line + "\n" + int_line + "\n" + cha_line
print(create_character("ren", 4, 2, 1))