matricules_existants = ["ETU001", "ETU002"]
filieres = ("GELO", "SRT", "DevWeb")
etudiants = []

print("Filières disponibles :")
for filiere_dispo in filieres:
    print(f"- {filiere_dispo}")
print(f"Nombre de filières : {len(filieres)}")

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
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }
        etudiants.append(etudiant)
        matricules_existants.append(matricule)
        print("Étudiant enregistré avec succès !")
        print()
        print("===== RÉSUMÉ =====")
        print(f"Matricule : {etudiant['matricule']}")
        print(f"Nom       : {etudiant['nom']}")
        print(f"Prénom    : {etudiant['prenom']}")
        print(f"Âge       : {etudiant['age']} ans")
        print(f"Filière   : {etudiant['filiere']}")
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

    elif choix == "2":
        if len(etudiants) == 0:
            print("Aucun étudiant enregistré.")
        else:
            print("Trier par : 1. Matricule  2. Nom  3. Âge  0. Aucun tri")
            critere = input("Votre choix : ")
            if critere == "1":
                liste = sorted(etudiants, key=lambda e: e["matricule"])
            elif critere == "2":
                liste = sorted(etudiants, key=lambda e: e["nom"])
            elif critere == "3":
                liste = sorted(etudiants, key=lambda e: e["age"])
            else:
                liste = etudiants
            print("===== LISTE DES ÉTUDIANTS =====")
            for e in liste:
                print(f"{e['matricule']} - {e['nom']} {e['prenom']} - {e['age']} ans - {e['filiere']}")
            print(f"Nombre total d'étudiants : {len(etudiants)}")

    elif choix == "3":
        print("1. Rechercher par matricule")
        print("2. Afficher par indice dans la liste")
        print("3. Vérifier si un matricule est dans la liste")
        sous_choix = input("Votre choix : ")

        if sous_choix == "1":
            mat = input("Matricule à rechercher : ")
            trouve = False
            for e in etudiants:
                if e["matricule"] == mat:
                    print(f"{e['matricule']} - {e['nom']} {e['prenom']} - {e['age']} ans - {e['filiere']}")
                    trouve = True
            if not trouve:
                print("Étudiant introuvable.")

        elif sous_choix == "2":
            indice = int(input("Indice (0 = premier étudiant) : "))
            if 0 <= indice < len(etudiants):
                e = etudiants[indice]
                print(f"{e['matricule']} - {e['nom']} {e['prenom']} - {e['age']} ans - {e['filiere']}")
            else:
                print("Indice invalide.")

        elif sous_choix == "3":
            mat = input("Matricule à vérifier : ")
            trouve = False
            for e in etudiants:
                if e["matricule"] == mat:
                    trouve = True
            if trouve:
                print("Cet étudiant appartient à la liste.")
            else:
                print("Cet étudiant n'est pas dans la liste.")

        else:
            print("Choix invalide.")

    elif choix in ["1", "4", "5", "6"]:
        print("Fonctionnalité à venir.")
    else:
        print("Choix invalide : entrez un nombre entre 1 et 7.")