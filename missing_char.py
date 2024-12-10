def missing_char(string: str, index: int) -> str:
    return string[:index] + string[index+1:]