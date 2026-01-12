import json
# dictionnaire
dictionnaire={
    'nom':'Bineta',
    'prenom':'Badiane',
    'matricule':'celibataire'
}
# sauveagarde ce dictionnaire  dans  un fichier data.json
with open('data.json','w') as fichier:
    json.dump(dictionnaire,fichier,indent=4)

print("dictionnaire sauvegarde dans data.json")

# lire et affichier les données
with open('data.json','r') as fichier:
    file=json.load(fichier)
    print("les donnes qui sont dans  le data.json")
    print(file)

    
    
# modifier matricule
dictionnaire['matricule']='mariée' 
print("matricule modifier")
print(dictionnaire)

# verifier et conserver
with open('data.json', 'w') as f:
    json.dump(dictionnaire, f, indent=4,)