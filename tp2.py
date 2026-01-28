#1 créer une fonction calcul_moyenne(liste_notes)

def calcul_moyenne(liste_notes):
    return sum(liste_notes) / len(liste_notes)

#2 créer une fonction mention (moyenne) qui retourne : Ajourné, passable, bien, très bien

def mention(moyenne) :
    if moyenne < 10 :
        return "Ajourne"
    elif moyenne < 12 :
        return "passable"
    elif moyenne < 15 :
        return "bien"
    else :
        return "tres bien"

#3 Tester avec plusieurs listes de notes

notes1 = [12, 15, 17]
notes2 = [8, 7, 10]
notes3 = [10, 10, 11]
notes4 = [15, 18, 17]
for notes in [notes1, notes2, notes3, notes4]:
    m = calcul_moyenne(notes)
    print("Notes :", notes, "moyenne :", m, "Mention :", mention(m))

