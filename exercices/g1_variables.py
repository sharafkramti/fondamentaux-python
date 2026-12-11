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

# L'âge doit être stocké dans un entier (int), car il peut être utilisé pour calculer, par exemple, la tranche d'âge d'une population.

# La note doit être stockée dans un nombre (float ou int), afin de pouvoir effectuer des calculs, comme le calcul d'une moyenne.


#--------Application 1.3 - Calculer comme une ou un Data Analyst----------

# 1. Le montant d'une vente de 4 fromages de chèvre à 5.80 € pièce.

quantite = 4
prix_piece = 5.80
montant_vente = quantite * prix_piece
print("Le montant total de la vente est :", montant_vente, "€")

#2. Le prix TTC d'un produit à 12 € HT avec une TVA de 5,5 %.

prix_ht = 12
tva = 5.5
montant_tva = prix_ht * tva / 100
prix_ttc = prix_ht + montant_tva
print("Prix TTC est :", prix_ttc, "€")

#3. Le nombre de cartons complets pour 50 bouteilles de jus, sachant qu'un carton contient 6 bouteilles (//), et le nombre de bouteilles restantes (%).

nombre_bouteilles = 50
bouteilles_par_carton = 6
cartons_complets = nombre_bouteilles // bouteilles_par_carton
bouteilles_restantes = nombre_bouteilles % bouteilles_par_carton
print("Nombre de cartons complets :", cartons_complets)
print("Nombre de bouteilles restantes :", bouteilles_restantes)

#4.Le chiffre d'affaires moyen par magasin, si les trois magasins ont fait 377.50 €, 279.10 € et 276.50 €. Arrondissez à 2 décimales.

magasin_1 = 377.50
magasin_2 = 279.10
magasin_3 = 276.50
moyenne = (magasin_1 + magasin_2 + magasin_3) / 3
moyenne_arrondie = round(moyenne, 2)
print("Le chiffre d'affaires moyen est :", moyenne_arrondie, "€")

# Questions de réflexion 
#1. L’opérateur % sert à déterminer le reste d’une division. Pour savoir si un nombre est pair ou impair, 
# on le divise par 2 à l’aide de l’opérateur %. Si le reste est égal à 0, alors le nombre est pair.
#2. Les parenthèses sont importantes parce qu'elles indiquent d'effectuer d'abord l'addition 
# des trois chiffres d'affaires, puis de diviser le résultat par 3.
# Sans parenthèses seul le chiffre d'affaire du magasin 3 sera diviser par 3.

#-----------Application 1.4 - Comparer-----------------------------

ca_riom = 279.10
objectif_riom = 300
print(ca_riom >= objectif_riom)
print(ca_riom != 0)
print(12 % 6 == 0 and 12 // 6 == 2)

#1.False
#2.True
#3.True
#--------------Application 1.5 - Combiner des conditions----------

quantite = 8
prix_unitaire = 5.80
categorie = "Crèmerie"
montant = quantite * prix_unitaire
print(montant > 40 and categorie == "Crèmerie")
print(quantite <= 0 or quantite > 100)
print(not (categorie == "Boissons"))
# 1. True
# 2. False
# 3. True
# Question de réflexion
# car une quantité ne peut pas être
#  à la fois inférieure ou égale à 0 et supérieure à 100.

#---------Exercice éclair - Dix questions, dix lignes de code---------
print(8 % 2 == 0) # True
print(45 % 7) #3
print(3 ** 5) #243
print(12 + 15 + 7 > 30) # True
print(25 / 5 >= 6) # False
print(4 * 5 == 20) # True
print(6 + 9 < 20 - 10) # False
print(10 > 5 and 2 < 3) # True
print(2 * 3 > 5 or 20 / 4 < 6) # True
print(4 ** 2 != 2 * 8) # false

#---------Application 1.6 - Formater un résultat---------
# Question de réflexion  
# Pour respecter le format monétaire, qui comporte toujours
#  deux chiffres après la virgule (les centimes).

#--------Application 1.7 - Convertir-------
#1
prix_ht = float(input("Entrez le prix hors taxe : "))
prix_ttc = prix_ht * 1.055
print(f"Prix TTC : {prix_ttc:.2f} €")
#2 
quantite = input("Entrez une quantité : ")
resultat = quantite * 2
print(resultat)

# Questions de reflexion
#1. J'ai obtenu 55 au lieu de 10, parce que Python a considéré la quantité comme un texte et l'a répétée deux fois. 
# Il n'a pas signalé d'erreur parce que la multiplication d'une chaîne de caractères par un entier est autorisée en Python.
#2. Python affiche une erreur parce que int() 
# ne peut pas convertir directement un texte contenant un nombre décimal.
#3. Parce que Python ne peut pas deviner le type de donnée que l'utilisateur souhaite saisir.
#  La valeur peut être un nombre, un prix, un nom ou une ville. Il faut donc utiliser int()
#  ou float() pour convertir le texte selon le besoin.

#--------------- Activité de fin de guide : la caisse de l'épicerie-------------


# --- Activité de fin de guide ---


produit = input("Nom du produit : ")
quantite = int(input("Quantité : "))
prix_unitaire = float(input("Prix unitaire : "))
montant = quantite * prix_unitaire
remise = montant >= 50
montant_final = montant - montant * 0.1 * remise
ca_journee = float(input("CA déjà réalisé aujourd'hui : "))
nouveau_ca = ca_journee + montant_final
print("====================")
print(f"Produit : {produit}")
print(f"Quantité : {quantite}")
print(f"Prix unitaire : {prix_unitaire:.2f} €")
print(f"Montant : {montant:.2f} €")
print(f"Remise appliquée : {remise}")
print(f"À payer : {montant_final:.2f} €")
print(f"CA de la journée : {nouveau_ca:.2f} €")
print("====================")

# Questions de réflexion 
#Les entrées : le nom du produit, la quantité, le prix unitaire et le chiffre
#  d'affaires déjà réalisé dans la journée.
#Le traitement : le calcul du montant de la vente, la vérification de l'application de la remise de 10 % et le calcul
#  du nouveau chiffre d'affaires de la journée.
#Les sorties : l'affichage du ticket de caisse avec les informations du produit, le montant à payer, la remise appliquée
#  et le chiffre d'affaires de la journée.
#2. Cette ligne m'a demandé plus de réflexion montant_final = montant - montant * 0.1 * remise
#   Parce que je devais comprendre comment Python utilise les valeurs True et False dans un calcul 
#   pour appliquer ou non la remise de 10 %.
#3. Si on saisit une quantité négative, Python effectue quand même le calcul
#  et affiche un montant négatif ou incorrect.
#  Le programme ne devrait pas accepter une quantité négative, car une quantité de produits vendus doit
#  être supérieure à 0. Il faudrait ajouter une vérification pour empêcher cette saisie.