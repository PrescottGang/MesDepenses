a = 3
b = 4 
result = a + b
print("la somme de a et b est:", result)

#la division 

c = result / 2
print("la division", c)

#le minimum
minimum = min(1, 9, -2, 7)
print("le minimum est:", minimum)

# le maximum

maximum = max(1, 9, -2, 7)
print("le maximum est:", maximum)

#l'arrondi

y = 8 / 3 + 2
arrondi = round(y)
print("l'arrondi de y est:", arrondi)


#la valeur absolue
z = -5
absolue = abs(z)
print("la valeur absolue de", absolue)

#addition
s = 45
s += 2
print("la nouvelle valeur de s est:", s)


g = 11
p = 2


print("la division entière de g par p est:", g // p)
print("le reste de la division de g par p est:", g / p)

#ordre decroissant
s = ("un", "deux", "trois")
resutat =reversed(s)
for element in resutat:
    print(element)
    

    #decroissant des entiers
x = (9, 0, 3, 5, 4, 7, 8)
z = sorted(x, reverse=True)
print(z)


latitude =" 37.24 N°"
longitude = "-115.41 W°"

print("Coordonnées géographiques : x =", longitude, ", y =", latitude)

import datetime 
now = datetime.datetime.now()
print("Date et heure actuelles :", now.strftime("%Y-%m-%d %H:%M:%S"))


# hello = "Hello, World!"
# print(hello.upper())
# print(hello.lower())
# print(hello.replace("World", "Python"))
# print(hello.split(", "))
# print(hello.startswith("Hello"))

# toto = "this is a sample string for testing."
# print(toto.capitalize())


#Entrez trois valeurs puis calculez la moyenne

print("Entrez trois valeurs pour calculer la moyenne.")
valeur1 = float(input("Entrez la première valeur: "))
valeur2 = float(input("Entrez la deuxième valeur: "))
valeur3 = float(input("Entrez la troisième valeur: "))
moyenne = (valeur1 + valeur2 + valeur3) / 3
print("La moyenne des trois valeurs est:", moyenne)

if (moyenne < 10):
    print("Moyenne insuffisante")
elif (moyenne >= 10 and moyenne < 12):
    print("Moyenne passable")
elif (moyenne >= 12 and moyenne < 14):
    print("Moyenne assez bien")
elif (moyenne >= 14 and moyenne < 16):
    print("Moyenne bien")
else:
    print("Moyenne très bien")





    /////////////////////////////////////////////

#Resolution d'une équation du second degré ax² + bx + c = 0
import cmath
print("Résolution de l'équation du second degré ax² + bx + c = 0")
a = float(input("Entrez le coefficient a: "))
b = float(input("Entrez le coefficient b: "))
c = float(input("Entrez le coefficient c: "))
delta = b**2 - 4*a*c
if delta > 0:
    x1 = (-b + cmath.sqrt(delta)) / (2*a)
    x2 = (-b - cmath.sqrt(delta)) / (2*a)
    print(f"Deux solutions réelles distinctes: x1 = {x1.real}, x2 = {x2.real}")
elif delta == 0:
    x = -b / (2*a)
    print(f"Une solution réelle double: x = {x}")
else:
    x1 = (-b + cmath.sqrt(delta)) / (2*a)
    x2 = (-b - cmath.sqrt(delta)) / (2*a)
    print(f"Deux solutions complexes: x1 = {x1}, x2 = {x2}")