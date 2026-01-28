class Etudiant:
    def __init__(self, nom, notes):
        self.nom = nom
        self.notes = notes

    def moyenne(self):
        return sum(self.notes) / len(self.notes)

etudiants = []

etudiants.append(Etudiant("jacob", [12, 14, 10]))
etudiants.append(Etudiant("gloria", [9, 11, 10]))

for e in etudiants:
    print(e.nom, ":", e.moyenne())
