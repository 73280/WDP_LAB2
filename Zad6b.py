droga = float(input("Podaj drogę: "))
spalanie = float(input("Podaj średnie spalanie (w l/100km): "))
paliwo = (droga/100)*spalanie
print(f"Przewidywane zużycie paliwa: {paliwo}")
koszt = round((paliwo * 6.5),2)
print(f"Przewidywany koszt podróży (cena paliwa 6.50): {koszt}")