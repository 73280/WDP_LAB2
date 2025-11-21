import random

droga = random.randint(10,200)
print("Wylosowana droga: ", droga)
spalanie = float(input("Podaj średnie spalanie (w l/100km): "))
cena = float(input("Podaj cenę paliwa za litr: "))
paliwo = (droga/100)*spalanie
print("Przewidywane zużycie paliwa: ", paliwo)
koszt = round((paliwo * cena),2)
print("Przewidywany koszt podróży (cena paliwa 6.50): ", koszt)