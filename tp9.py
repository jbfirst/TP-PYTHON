# fichier csv d'employés
import csv

salaires = {}

with open("employes.csv", "r") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        dept = ligne["departement"]
        salaire = float(ligne["salaire"])

        if dept not in salaires:
            salaires[dept] = []
        salaires[dept].append(salaire)

# Calcul des moyennes
with open("rapport.txt", "w") as f:
    for dept in salaires:
        moyenne = sum(salaires[dept]) / len(salaires[dept])
        f.write(f"{dept} : {moyenne}\n")
