# Guide 1 - Variables, types et opérateurs.
#------Appliation 1.1 Créer vos premières variables----------

produit = "Miel de montagne"
quantite = 3
prix_unitaire = 9.90

print(produit)
print(quantite)
print(prix_unitaire)

stock = 5

stock = stock + 12

print(stock)

#---------Question de réflexion----
# 1 Le prix unitaire s'affiche à 9.9, car le 0 placé après la virgule ne change pas, la valeur reste la même.
# 2 Python effectue d'abord le calcul à droite, puis il range le résultat à gauche.

#------------Application 1.2 - Reconnaître les types------------------
ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"

print(type(ville))
print(type(nb_clients))
print (type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postal))