import math

def equation_second_degre(a, b, c):
    delta = b**2 - 4*a*c
    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2*a)
        x2 = (-b + math.sqrt(delta)) / (2*a)
        return f"Deux solutions : x1 = {x1}, x2 = {x2}"
    elif delta == 0:
        x = -b / (2*a)
        return f"Une solution : x = {x}"
    else:
        return "Aucune solution réelle"

print(equation_second_degre(1, 2, 1))  # Exemple d'utilisation