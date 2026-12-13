nombre = int(input("Combien d'étudiants voulez-vous ajouter ? "))

for i in range(nombre):
    print(f"--- Étudiant {i + 1} ---")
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
        print("Erreur : filière invalide. Choisissez parmi : GELO, SRT, DevWeb.")
    else:
        etudiant = {
            ...
        }
        etudiants.append(etudiant)
        matricules_existants.append(matricule)
        ...