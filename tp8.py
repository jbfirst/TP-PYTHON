#1 Tri à bulles
def tri_bulles(liste):
    for i in range(len(liste)):
        for j in range(0, len(liste) - i - 1):
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
    return liste

#2 Recherche linéaire
def recherche_lineaire(liste, valeur):
    for i in range(len(liste)):
        if liste[i] == valeur:
            return i
    return -1

#3 Test
liste = [5, 3, 8, 1]
print(tri_bulles(liste))
print(recherche_lineaire(liste, 8))
