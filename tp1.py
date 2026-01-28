#1 Ecrire un programme qui demande à l'utilisateur son nom et son age

nom = input("Entrez votre nom :")
age = int(input("Entrez votre age :"))

#2 Afficher s'il est mineur ou majeur

if age < 18:
    print(f"{nom}, vous êtes mineur .")
else :
    print(f"{nom}, vous êtes  majeur .")
#3 Afficher tous les nombres pairs entre 1 et 100 
print("Nombres pairs entre 1 et 100 :")
for i in range(1, 101):
    if i % 2 == 0:
        print(i)
