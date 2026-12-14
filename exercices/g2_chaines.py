#------------Application 2.1 - Indexer----------
produit = "Fromage de chèvre"
print(produit[0]) # F
print(produit[-1]) # e
print(produit[8]) #d
# Question de réflexion: L'espace est considéré comme un caractère. L'index du « d » de « de » est 8.

#---------Apllicacation 2.2---------
vente = "CLE-2026-02-04-V021"
print(vente [0:3])
print(vente[4:14])
print(vente[-4:])
print(vente[9:11])
# Questions de réflexion
# 1 Parce que la différence entre la fin et le début donne directement le nombre de caractères extraits. Fin - débur donne le nombre de caractères
# 2 Non, cette méthode ne fonctionnerait pas correctement si un magasin avait un code de 4 lettres, car les positions des autres informations changeraient

#-----------Application 03------------
libelle = "Jus de pomme bio 1L"
print(len(libelle))
print("bio" in libelle)
print("Bio" in libelle)
print(libelle.endswith("1L"))
print(libelle.startswith("Jus"))
#---------Application 2.4----------
m1 = "ISSOIRE"
m2 = " issoire"
m3 = "Issoire  "
print(m1 == m2) # false

m1_nettoyer = m1.strip().capitalize()
m2_nettoyer = m2.strip().capitalize()
m3_nettoyer = m3.strip().capitalize()

print(m1_nettoyer)
print(m2_nettoyer)
print(m3_nettoyer)

print(m1_nettoyer == m2_nettoyer == m3_nettoyer)
# 2 Les trois valeurs sont identiques après le nettoyage.
print(f"[{m1}]")
print(f"[{m2}]")
print(f"[{m3}]")

# Questions de réflexion
#1. Il faut nettoyer d'abord avec strip().
ville = " issoire"
print(ville.strip().capitalize())
print(ville.capitalize().strip())
# Les résultats ne sont pas les mêmes parce qu'il y a un espace au début. Si on utilise capitalize() puis strip(), l'espace reste au début pendant l'application de capitalize(),
#  donc la première lettre ne passe pas en majuscule.
#3. capitalize() met uniquement la première lettre du texte en majuscule.
# title() met la première lettre de chaque mot en majuscule.

#-----------Application 2.5---------
prix_brut = "9,90"
#print(prix_brut.float(prix_brut)) #AttributeError: 'str' object has no attribute 'float'


prix_corriger = prix_brut.replace(",", ".")

prix = float(prix_corriger)

prix_total = prix * 3

print(prix_total)

#Question de réflexion : les virgules proviennent du logiciel Excel.

#-----------Application 2. 6-------------
date_vente = "2026-02-04"

annee, mois, jour = date_vente.split("-")

print(annee)
print(mois)
print(jour)
date_francaise = f"{jour}/{mois}/{annee}"

print(date_francaise)

# Question de réflexion
#- Slicing : extrait les caractères selon leurs positions. 
# Si la longueur ou la position des éléments change, on risque d'obtenir des résultats incorrects.
#- Split : sépare le texte à partir d'un séparateur (par exemple -). 
# Elle est plus flexible si la longueur des éléments change, tant que le séparateur reste le même.

#----------8. Activité de fin de guide : nettoyer une ligne de vente----------

 
ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"

# 1 Découper la ligne avec split()
id_vente, magasin, produit, quantite, prix_unitaire = ligne.split(";")

# 2 Nettoyer les données
id_vente = id_vente.strip()
magasin = magasin.strip().capitalize()
produit = produit.strip().capitalize()

quantite = int(quantite.strip())
prix_unitaire = float(prix_unitaire.strip().replace(",", "."))

# 4 Calculer le montant de la vente
montant = quantite * prix_unitaire

# 5 Vérifier l'identifiant
identifiant_valide = id_vente.startswith("V")

# 6 Afficher le résumé
print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} * {prix_unitaire:.2f} € = {montant:.2f} €")
print(f"Identifiant valide : {identifiant_valide}")

# Questions de réflexions
# 1. J’ai appliqué plusieurs transformations : découper la ligne avec le point-virgule,
#  supprimer les espaces inutiles, mettre le magasin et le produit avec une majuscule au début, convertir la quantité en entier (int) 
#  et le prix en nombre décimal (float), puis calculer le montant de la vente.
#Les transformations invisibles à l’oeil nu sont principalement la conversion des types de données et la suppression des espaces inutiles. 

# 2. Il faudrait que Python sache lire plusieurs lignes automatiquement, répéter les mêmes opérations sur chaque ligne,
#  vérifier les données et détecter les erreurs. Cela permettrait de gagner
#  du temps et de traiter un grand nombre de données plus facilement.