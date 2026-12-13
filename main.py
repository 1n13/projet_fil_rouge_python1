matricules_existants = ["ETU001", "ETU002"]
filieres = ("GELO", "SRT", "DevWeb")
etudiants = []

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
