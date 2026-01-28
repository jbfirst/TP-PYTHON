#1 stocker une liste d'etudients (nom, age, moyenne)
etudiants = [
    {"nom": "jacob", "age": 20, "moyenne": 12},
    {"nom": "Sara", "age": 19, "moyenne": 9},
    {"nom": "ignace", "age": 22, "moyenne": 14}
]

#2 Afficher les etudiants admis (moyenne >= 10)

print("etudiants admis :")
for etu in etudiants:
    if etu["moyenne"] >= 10:
        print(etu["nom"])

#3 calculer la moyenne générale de la classe

somme = 0
for etu in etudiants:
    somme += etu["moyenne"]

moyenne_generale = somme / len(etudiants)
print("Moyenne generale de la classe :", moyenne_generale)