import json

# Liste des tâches
taches = []


# 1. Ajouter une tâche
def ajouter_tache():
    titre = input("Donner le titre de la tâche : ")
    description = input("Donner la description : ")

    identifiant = len(taches) + 1

    tache = {
        "id": identifiant,
        "titre": titre,
        "description": description,
        "statut": "En cours"
    }

    taches.append(tache)
    print("Tâche ajoutée avec succès !")


# 2. Afficher les tâches
def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        for tache in taches:
            print("--------------------")
            print("ID :", tache["id"])
            print("Titre :", tache["titre"])
            print("Description :", tache["description"])
            print("Statut :", tache["statut"])


# 3. Rechercher une tâche
def rechercher_tache():
    try:
        id_recherche = int(input("Donner l'ID de la tâche : "))

        for tache in taches:
            if tache["id"] == id_recherche:
                print("Tâche trouvée :")
                print(tache)
                return

        print("Tâche introuvable.")

    except ValueError:
        print("Erreur : veuillez saisir un nombre.")


# 4. Modifier une tâche
def modifier_tache():
    try:
        id_modifie = int(input("Donner l'ID de la tâche à modifier : "))

        for tache in taches:
            if tache["id"] == id_modifie:
                nouveau_titre = input("Nouveau titre : ")
                nouvelle_description = input("Nouvelle description : ")

                tache["titre"] = nouveau_titre
                tache["description"] = nouvelle_description

                print("Tâche modifiée avec succès !")
                return

        print("Tâche introuvable.")

    except ValueError:
        print("Erreur : veuillez saisir un nombre.")


# 5. Supprimer une tâche
def supprimer_tache():
    try:
        id_supprime = int(input("Donner l'ID de la tâche à supprimer : "))

        for tache in taches:
            if tache["id"] == id_supprime:
                taches.remove(tache)

                # Refaire les numéros des tâches
                for i in range(len(taches)):
                    taches[i]["id"] = i + 1

                print("Tâche supprimée avec succès !")
                return

        print("Tâche introuvable.")

    except ValueError:
        print("Erreur : veuillez saisir un nombre.")


# 6. Marquer une tâche comme terminée
def terminer_tache():
    try:
        id_termine = int(input("Donner l'ID de la tâche terminée : "))

        for tache in taches:
            if tache["id"] == id_termine:
                tache["statut"] = "Terminée"
                print("Tâche marquée comme terminée !")
                return

        print("Tâche introuvable.")

    except ValueError:
        print("Erreur : veuillez saisir un nombre.")


# 7. Sauvegarder les tâches dans un fichier
def sauvegarder_taches():
    try:
        fichier = open("taches.json", "w")
        json.dump(taches, fichier)
        fichier.close()
        print("Les tâches sont sauvegardées.")

    except OSError:
        print("Erreur : impossible de sauvegarder le fichier.")


# 8. Charger les tâches depuis le fichier
def charger_taches():
    try:
        fichier = open("taches.json", "r", encoding="utf-8")
        donnees = json.load(fichier)
        fichier.close()

        if isinstance(donnees, list):
            taches.clear()
            for tache in donnees:
                if isinstance(tache, dict) and "id" in tache and "titre" in tache and "description" in tache and "statut" in tache:
                    taches.append(tache)
            print("Les tâches sont chargées.")
        else:
            print("Erreur : le contenu du fichier est incorrect.")

    except FileNotFoundError:
        print("Aucun fichier trouvé. Une nouvelle liste sera créée.")

    except json.JSONDecodeError:
        print("Erreur : le fichier est corrompu.")

    except OSError:
        print("Erreur : impossible de lire le fichier.")


# 9. Menu principal
def menu():
    while True:
        print("\n===== GESTION DES TACHES =====")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Rechercher une tâche")
        print("4. Modifier une tâche")
        print("5. Supprimer une tâche")
        print("6. Marquer une tâche comme terminée")
        print("7. Sauvegarder les tâches")
        print("8. Quitter")

        try:
            choix = int(input("Votre choix : "))

            if choix == 1:
                ajouter_tache()
            elif choix == 2:
                afficher_taches()
            elif choix == 3:
                rechercher_tache()
            elif choix == 4:
                modifier_tache()
            elif choix == 5:
                supprimer_tache()
            elif choix == 6:
                terminer_tache()
            elif choix == 7:
                sauvegarder_taches()
            elif choix == 8:
                sauvegarder_taches()
                print("Au revoir !")
                break
            else:
                print("Choix invalide.")

        except ValueError:
            print("Erreur : veuillez saisir un nombre.")


# Exécution du programme
charger_taches()
menu()
