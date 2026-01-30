def square(value):
    if not isinstance(value, (int, float)):
        print("Le paramètre doit être un nombre !")
        return None

    return value ** 2


print(square(5))
print(square(3.5))
print(square("defg"))