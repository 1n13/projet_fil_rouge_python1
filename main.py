matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age = int(input("Âge : "))
filiere = input("Filière : ")

if age >= 16:
    print("Âge valide.")
else:
    print("Erreur : l'étudiant doit avoir au moins 16 ans.")