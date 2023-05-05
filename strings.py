def without_end(string):
    new_string = string[:-1][1:]
    if len(new_string) >= 2:
        return new_string
    else:
        return "too short"

def partstring2(string, a, c):
    new_string = string[a:len(string):c]
    return new_string

def in1to10(n, outside_mode):
    if outside_mode == True:
        if n > 10:
            return True
        elif n < 1:
            return True
        else:
            return True
    if outside_mode == False:
        if n > 10:
            return 
        elif n < 1:
            return 
        else:
            return True

def missing_char(string, index):
    return string[:index] + string[index+1:]

def first_two(string):
     if len(string) <=2:
        return string
     else:
         return string[:2]

def cat_dog(string):
    dog = 0
    cat = 0
    for i in string.split():
        if i == 'dog':
            dog += 1
        elif i == 'cat':
            cat += 1
    if cat == dog:
        return True
    else:
        return False