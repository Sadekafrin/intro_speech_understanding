'''
def arithmetic(x, y):
    if isinstance(x, str):
        if isinstance(y, str):
            return x + y
        if isinstance(y, float):
            return x * int(y)

    if isinstance(x, float):
        if isinstance(y, str):
            return str(x) + y
        if isinstance(y, float):
            return x * y

