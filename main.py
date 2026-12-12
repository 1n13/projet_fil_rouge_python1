matricules_existants = ["ETU001", "ETU002"]


matricule = input("Matricule : ")
if matricule in matricules_existants:
    print("Matricule déjà utilisé.")
else:
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

if age < 16:
    print("Erreur : l'étudiant doit avoir au moins 16 ans.")
elif matricule in matricules_existants:
    print("Erreur : ce matricule existe déjà.")
else:
    print("Informations valides.")