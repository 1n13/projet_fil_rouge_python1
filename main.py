matricules_existants = ["ETU001", "ETU002"]

matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age = int(input("Âge : "))
filiere = input("Filière : ")

if age < 16:
    print("Erreur : l'étudiant doit avoir au moins 16 ans.")
elif matricule in matricules_existants:
    print("Erreur : ce matricule existe déjà.")
else:
    print("Étudiant enregistré avec succès !")
    print()
    print("===== RÉSUMÉ =====")
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom}")
    print(f"Prénom    : {prenom}")
    print(f"Âge       : {age} ans")
    print(f"Filière   : {filiere}")
    print("==================")