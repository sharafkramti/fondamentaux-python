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

#------------ Question de reflexion------------
# 1. Le code postal doit être stocké dans une chaîne de caractères str, car il n'est pas utilisé pour effectuer des calculs.

# 2.Le numéro de téléphone doit également être stocké dans une chaîne de caractères str, car il peut commencer par 0 et n'est pas utilisé pour effectuer des calculs.

#L'âge doit être stocké dans un entier (int), car il peut être utilisé pour calculer, par exemple, la tranche d'âge d'une population.

#La note doit être stockée dans un nombre (float ou int), afin de pouvoir effectuer des calculs, comme le calcul d'une moyenne.
# 
