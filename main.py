matricules_existants = ["ETU001", "ETU002"]
filieres = ("GELO", "SRT", "DevWeb")

print("Filières disponibles :")
for filiere_dispo in filieres:
    print(f"- {filiere_dispo}")
print(f"Nombre de filières : {len(filieres)}")

matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age = int(input("Âge : "))
filiere = input("Filière : ")

if age < 16:
    print("Erreur : l'étudiant doit avoir au moins 16 ans.")
elif matricule in matricules_existants:
    print("Erreur : ce matricule existe déjà.")
elif filiere not in filieres:
    print("Erreur : la filière saisie est invalide.")

    if choix == "7":
        print("Au revoir !")
        break
    elif choix in ["1", "2", "3", "4", "5", "6"]:
        print("Fonctionnalité à venir.")
    else:
        print("Choix invalide : entrez un nombre entre 1 et 7.")else:
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    print("Étudiant enregistré avec succès !")
    print()
    print("===== RÉSUMÉ =====")
    print(f"Matricule : {etudiant['matricule']}")
    print(f"Nom       : {etudiant['nom']}")
    print(f"Prénom    : {etudiant['prenom']}")
    print(f"Âge       : {etudiant['age']} ans")
    print(f"Filière   : {etudiant['filiere']}")
    print("==================")