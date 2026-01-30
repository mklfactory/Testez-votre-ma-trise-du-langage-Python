def log_decorator(func):
    def wrapper():
        print(f"Appel de la fonction {func.__name__}")
        func()
        print(f"Fin de l'exécution de {func.__name__}")
    return wrapper

@log_decorator
def function_test():
    print("Cette fonction ne prend pas d'arguments.")

function_test()