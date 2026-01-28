#1 Création du fichier notes.txt contenant des notes
with open("notes.txt", "w") as f:
    f.write("10\n12\n14\n8\n")

#2 Lecture du fichier et calcul de la moyenne
with open("notes.txt", "r") as f:
    notes = [int(ligne) for ligne in f]

moyenne = sum(notes) / len(notes)

#3 Écriture du résultat dans un fichier resultat.txt
with open("resultat.txt", "w") as f:
    f.write("La moyenne est : " + str(moyenne))
