#

try:
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxième nombre : "))
    resultat = a / b
    print("Résultat :", resultat)
except ZeroDivisionError:
    print("Erreur : division par zéro interdite.")
except ValueError:
    print("Erreur : saisie invalide.")
finally:
    print("Fin du programme.")
