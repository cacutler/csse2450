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
