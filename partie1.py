# lire le contenu du fichier et affichier dans le terminal
with open("note.txt" ,"r") as file:
    fichier=file.read()
    print(fichier)

# ajouter une nouvelle ligne 

# with open("note.txt" , "a+") as file:
#     file.write("\nbonjours la P9")

# suuprimer la dernier ligne du fichier
file = open("note.txt", "r")
lignes = file.readlines()
file.close()

# enlever la ligne bonjours la P9
nouvelles_lignes = []
for ligne in lignes:
    if ligne.strip() != "bonjours la P9":
        nouvelles_lignes.append(ligne)

# réécrire le fichier
f = open("note.txt", "w")
f.writelines(nouvelles_lignes)
f.close() 

# le fichier n existe pas 
try:
    with open("note.txt" ,"r") as file:
        print("le fichier existe")
except FileNotFoundError: 
    print("Le fichier n'a pas été trouvé.")
