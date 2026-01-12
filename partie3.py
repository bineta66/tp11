import json
import os

fichier = "donne.json"

# Valeur par défaut
compteur = 0

# Vérifier si le fichier existe
if os.path.exists(fichier):
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            data = json.load(f)
            compteur = data["compteur"]
    except:
        # (fichier vide ou mal forme)
        print("fichier mal forme ou vide ")
        compteur = 0
else:
    # Créer le fichier s il n existe pas
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump({"compteur": compteur}, f)

print("Valeur actuelle du compteur :", compteur)
while True:
    print("====COMPTEUR====")
    print("1 - Augmenter")
    print("2 - Diminuer")

    choix = input("Votre choix : ")

    if choix == "1":
        compteur += 1
    elif choix == "2":
        compteur -= 1
    else:
        print("Choix invalide")
        break

    # Sauvegarde du nouveau compteur
    with open(fichier, "w", encoding="utf-8") as f:
       json.dump({"compteur": compteur}, f)

       print("Nouvelle valeur du compteur :", compteur)
