#1 Demande d'une phrase a l'utilisateur

phrase = input("Entrez une phrase : ")

#2 Découpage en mots
mots = phrase.split()

#3 Nombre de mots
print("Nombre de mots :", len(mots))

#4 Mot le plus long
mot_long = max(mots, key=len)
print("Mot le plus long :", mot_long)

#5 Vérification du palindrome
phrase_nettoyee = phrase.replace(" ", "").lower()
if phrase_nettoyee == phrase_nettoyee[::-1]:
    print("La phrase est un palindrome.")
else:
    print("La phrase n'est pas un palindrome.")
