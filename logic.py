def squirrel_play(temp: int, is_summer: bool) -> bool:
    #Implemented the squirrel_play function.
    if is_summer:
        if temp >= 60 and temp <= 100:
            return True
    else:
        if temp >= 60 and temp <= 90:
            return True
    return False
def date_fashion(you: int, date: int) -> int:
    #Implemented the date_fashion function.
    if you >= 8 or date >= 8:
        return 2
    elif you <= 2 or date <= 2:
        return 0
    else:
        return 1