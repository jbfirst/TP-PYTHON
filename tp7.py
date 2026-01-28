# créer une classe etudiant

class Etudiant:
    def __init__(self, nom, matricule, notes):
        self.nom = nom
        self.matricule = matricule
        self.notes = notes

# calcule de la moyenne et affichase des informations
    def calculer_moyenne(self):
        return sum(self.notes) / len(self.notes)

    def afficher_infos(self):
        print("Nom :", self.nom)
        print("Matricule :", self.matricule)
        print("Moyenne :", self.calculer_moyenne())

# Test
etu1 = Etudiant("jacob", "A123", [12, 14, 10])
etu1.afficher_infos()
