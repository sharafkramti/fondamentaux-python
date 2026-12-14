#--------------Application 5.1 - Alerte de stock---------
#stock = 12
#seuil_alerte = 5
#if stock < seuil_alerte:
 #   print("Alerte : réapprovisionner")
#print("Stock actuel :", stock)
# Question de reflexion
# 
#Si le dernier print() est indenté sous le if,
#  l'affichage du stock se fera uniquement si la
#  condition est vraie.

#En revanche, si le dernier print() est aligné avec le if (sans indentation),
#  l'affichage du stock se fera dans tous les cas, 
# que la condition soit vraie ou fausse.

#---------Application 5.2 - Pair ou impair-----------

#nombre = int(input("propose un nombre "))

#if nombre % 2 == 0:
#    print("Le nombre de produits est pair")
#else:
#    print("Le nombre de produits est impair")
#----------Application 5.3 - Classer les ventes-----------

#vente = int(input("proposer une vente "))
#if vente >= 10:
#    print("vente petite")
#elif 10 >= vente >= 30:
#    print("vente moyenne")
#elif 30 >= vente >= 60:
#    print("vente grosse")
#elif vente > 60:

# print("vente exceptionnelle")

# Pour 9.99 ValueError: invalid literal for int() with base 10: '9.99'
# Pour 10 pas d'erreurs
# Pour 29.99 ValueError: invalid literal for int() with base 10: '29.99'
# Pour 30 pas d'erreurs
# Pour 60 pas d'erreurs

# Question de réflexion 
#1 une vente de 75 euros est classé petite puisque les conditions sont inverséés
# Il est indispensable de tester les valeurs limites pour vérifier
#  que chaque montant est classé dans la bonne catégorie.
#  Cela permet de détecter les erreurs dans les conditions,
#  notamment lorsqu'on utilise <, > ou >=. 
#  J'ai également compris qu'il faut lire attentivement
#  un barème métier pour respecter les limites entre les différentes catégories
#
# --------Application 5.4 - Livraison gratuite (le retour)---------
#montant = float(input("Entrez le montant de la commande : "))
#ville = input("Entrez votre ville : ")

#if montant >= 60:
 #   livraison = 0
#elif ville == "Clermont-Ferrand":
 #   livraison = 3
#else:
 #   livraison = 6.50

#total = montant + livraison

#print("Prix de la livraison :", livraison, "€")
#print("Total à payer :", total, "€")
# Questions de réflexion
# - Le pseudo-code (guide 0) : tu expliques
#  les étapes avec des mots simples, sans respecter
#  la syntaxe d'un langage informatique.
# Le code Python : tu dois traduire ces étapes avec 
# des instructions précises que Python peut exécuter.

#-----------Application 5.5 - Détecter des champs vides-----
prix_saisi = " "

if prix_saisi:
    print("Le champ est rempli")
else:
    print("Le champ est vide")

# correction 
prix_saisi = " "

if prix_saisi.strip():
    print("Le champ est rempli")
else:
    print("Le champ est vide")

# Questions de reflexion
#Un champ rempli d'espaces est considéré comme un piège parce que, 
# pour Python, une chaîne contenant des espaces est une valeur non 
# vide (True).

#Mais en réalité, un espace ne contient aucune information utile.
#  Il faut donc le considérer comme une valeur manquante.

#------------Activité de fin de guide----------------


vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "-5", "prix": "2.10"}

erreur = ""


identifiant = vente["id"].strip()

if not identifiant.startswith("V") or len(identifiant) != 4:
    erreur = "Identifiant invalide"


elif vente["magasin"].strip() not in ["Clermont", "Riom", "Issoire"]:
    erreur = "Magasin inconnu"


elif not vente["quantite"].strip():
    erreur = "Quantité vide"

else:
    quantite = int(vente["quantite"].strip())

    if quantite <= 0:
        erreur = "Quantité non positive"


if not erreur:
    prix = vente["prix"].strip()

    if not prix:
        erreur = "Prix vide"
    else:
        prix = float(prix.replace(",", "."))

        if not 0.10 <= prix <= 100:
            erreur = "Prix hors limites"

if erreur:
    print(f"Vente {identifiant} rejetée : {erreur}")
else:
    montant = quantite * prix
    print(f"Vente {identifiant} valide : montant {montant:.2f} €")