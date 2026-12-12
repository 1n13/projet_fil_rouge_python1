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
    
    while True:
    print("========================================")
    print("        GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")
    choix = input("Votre choix : ")

    if choix == "7":
        print("Au revoir !")
        break
    elif choix in ["1", "2", "3", "4", "5", "6"]:
        print("Fonctionnalité à venir.")
    else:
        print("Choix invalide : entrez un nombre entre 1 et 7.")