def without_end(string: str) -> str:
    if len(string[:-1][1:]) >= 2:
        return string[:-1][1:]
    return "too short"
def partstring2(string: str, a: int, c: int) -> str:
    return string[a:len(string):c]
def in1to10(n: int, outside_mode: bool) -> bool:
    if outside_mode:
        if n > 10:
            return True
        elif n < 1:
            return True
        else:
            return True
    if not outside_mode:
        if n > 10:
            return False
        elif n < 1:
            return False
        else:
            return True
def missing_char(string: str, index: int) -> str:
    return string[:index] + string[index + 1:]
def first_two(string: str) -> str:
    if len(string) <= 2:
        return string
    else:
        return string[:2]
def cat_dog(string: str) -> bool:
    dog = 0
    cat = 0
    for i in string.split():
        if i == 'dog':
            dog += 1
        elif i == 'cat':
            cat += 1
    if cat == dog:
        return True
    return False