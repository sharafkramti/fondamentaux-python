#----------Application 6.1 - Premières boucles--------------
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
for produit in produits:
    print(f"Produit : {produit.upper()}")
print("Fin de la liste")

chaine = "VOLCANS"
for lettre in chaine:
    print(lettre)

prix = [3.20, 2.10, 9.90, 3.50 ]
prix.append(5.00)
tva = 5.5

for p in prix:
    prix_ttc = p * (1 + tva / 100)
    print(f" Prix TTC : {prix_ttc:.2f} €")

#Question de réflexion
#J'ai ajouté une seule ligne avec la méthode prix.append(). 
# Cela permet d'ajouter plusieurs produits à la liste sans avoir besoin d'écrire une ligne de code pour chaque produit. 
# C'est plus pratique que la méthode « une ligne par produit
#---------Application 6.2 - Numéroter et projeter------------
prix_miel = 9.90

for quantite in range (1, 11):
    prix= quantite *prix_miel
    print(prix)

top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
for rang, produit in enumerate(top_produits, start=1):
    print(f"{rang}. {produit}")

#-----------Application 6.3 - Accumuler---------
quantites = [6, 2, 8, 3, 8, 1]

prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]
somme = 0
for quantite in quantites:
      somme = somme + quantite
      print(f"somme: {somme:.2f}€") 

#s = sum(quantites) # c'est la meme
#print(s)
ca = 0
for i in range(len(quantites)):
    ca +=  quantites[i] *prix[i]
    print(ca)
    print(f"chiffre_d'affaire: {ca:.2f}€") 


seuil = 1
for min in quantites:
    if min <= seuil:
     print(f"minimum:{min}")

# Questions de reflexion
#  Si la liste des prix contient moins d'éléments que la liste des quantités, une erreur
#  peut se produire lors de l'accès à un élément inexistant.
#   ca +=  quantites[i] *prix[i]
#                         ~~~~^^^
#IndexError: list index out of range

#--------------Application 6.4 - Compter et filtrer----------

quantites = ["6", "", "8", "deux", "3", "-5", "4"]

vide = 0
for quantite in quantites:
    if quantite.strip() == "" :
        vide += 1
print(f"quantité vide est de : {vide}")

# 2.Construisez la liste quantites_valides qui ne contient que les 
# quantités numériques et positives, converties en int.
#  Indice : texte.isdigit() renvoie True si le texte
#  ne contient que des chiffres ("-5".isdigit() vaut False).

quantite_valides = []

for quantite in quantites:
    if quantite.strip().isdigit():
        quantite = int(quantite)
        quantite_valides.append(quantite)       
        

print("La liste des quantités valides :", quantite_valides)

#3. le nombre de valeurs rejetées et le taux de rejet en pourcentage.

Nbr_valeur_rejete = len(quantites) -len(quantite_valides)
print(f" nombre des valeurs rejeter: {Nbr_valeur_rejete}")
taux_de_rejet = (Nbr_valeur_rejete / len(quantites)) *100
print(f"taux de rejt en %: {taux_de_rejet}")
# Questions de réflexion
# 1. Le taux de rejet est de 45 % (ce qui est élevé). J'introduis la bibliothèque w2n,
#  qui permet de convertir les nombres écrits en lettres en chiffres.
# 2. isdigit() accepte uniquement les caractères numériques positifs (sans signe ni séparateur décimal).
#  C'est donc une limitation, car cette méthode
#  ne reconnaît pas les nombres négatifs ni les nombres décimaux.

#--------------Application 6.5 - Alerte de stock pour tous les produits---------
stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}
for produit, quantite in stock.items():
    print(f"{produit} : {quantite}")
    if quantite == 0:
        print(f"RUPTURE:{quantite}")
    elif quantite < 5:
        print(f"A commander: {quantite}")
       
           
seuil = 5
a_commander = []
for produit, quantite in stock.items():
   if quantite < seuil:
      a_commander.append(produit)

print(",".join(a_commander))

#----------Application 6.6 - Regrouper-------
ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]
#1 Calculez le nombre de ventes par catégorie.
nombre_de_vente = {}
for vente in ventes:
    categorie = vente["categorie"]
    print(categorie)
   
    if categorie in nombre_de_vente:
        nombre_de_vente[categorie] += 1
    else:
         nombre_de_vente[categorie] = 1

print(nombre_de_vente)
##2 Calculez la quantité vendue par produit
quantite_vendu= {}

for vente in ventes:
    produit = vente["produit"]
    quantite  = vente ["quantite"]

    if produit in quantite_vendu:
        quantite_vendu[produit] += quantite
    else:
        quantite_vendu[produit] = quantite
       
print(quantite_vendu)

# Calculez le chiffre d'affaires par catégorie, arrondi à 2 décimales à l'affichage.
chiffre_daffaire = {}

for vente in ventes:
    prix = vente["prix"]
    categorie = vente["categorie"]
    quantite = vente["quantite"]
    print(prix)
    if categorie in chiffre_daffaire:
        chiffre_daffaire[categorie] += round(prix*quantite,2)
        
    else:
        chiffre_daffaire[categorie] = round(prix*quantite,2)
print(chiffre_daffaire)

#questions de réflexion
#1. 1. La différence entre les exercices 1, 2 et 3 se situe au niveau de la boucle et de la condition.

#La structure de la boucle reste identique, mais c'est la condition qui change.

#----------Application 6.7 - Objectif d'épargne----------

#1. Avec une boucle while, calculez le nombre de semaines nécessaires et affichez le montant épargné semaine après semaine.

somme = 480
epargne = 0
nombre_de_semaine = 0
while epargne <= somme:
    nombre_de_semaine += 1
    epargne += 35
print(nombre_de_semaine)

#2. Écrivez une boucle qui demande une quantité avec input() jusqu'à ce que l'utilisateur ou l'utilisatrice tape un nombre entier positif (indice : isdigit())

quantite = input("Entrez une quantité positive : ")

while not quantite.isdigit() or int(quantite) <= 0:
    print("Erreur: veuillez saisir un entier positif.")
    quantite = input("Entrez une quantité positive : ")

print("Quantité valide:", int(quantite))

#Questions de réflexion
# Parce qu'on ne connaît pas à l'avance le nombre de semaines nécessaires.

#On veut répéter l'épargne tant que le montant épargné est inférieur à 480 €.

#----------------Application 6.8 - Chercher la première grosse vente------------------

montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]

grosse_vente = False

for position, montant in enumerate(montants):
    if montant > 50:
        print("position :", position)
        print("montant :", montant, "€")
        grosse_vente = True
        break
    print (grosse_vente)
if not grosse_vente:
   print("Aucune grosse vente")

#Question de reflexion
# On arrête la boucle parce que l'objectif est atteint :
# on cherche la première valeur supérieure au seuil.
# Ce qui peut changer, c'est le temps de calcul.
#---------------Activité de fin de guide : le bilan de la semaine---------
ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
]

#1.Ajoutez à chaque vente une clé "montant" (arrondie à 2 décimales).
for vente in ventes:
    vente["montant"] = round(vente["quantite"] * vente["prix"], 2)
print(ventes)
#2.Calculez le chiffre d'affaires total et le montant moyen par vente.
c_affaire = 0
for vente in ventes:
    montant = vente["montant"]
    
    c_affaire += montant
print(f"chiffre d'affaire totla: {c_affaire}")

montant_moyen = c_affaire/len(ventes)
print(f"monatnt moyen: {montant_moyen}")

#3---------Calculez le chiffre d'affaires par magasin et par jour.----------
chiffre_affaire = {}
for vente in ventes:
    magasin = vente["magasin"]
    jour = vente["jour"]
    montant = vente ["quantite"] * vente["prix"]
    if magasin not in chiffre_affaire:
        chiffre_affaire[magasin] = {}
    if jour not in chiffre_affaire:
            chiffre_affaire[magasin] [jour] = 0
    chiffre_affaire[magasin] [jour] += montant 
print(chiffre_affaire)

#----------Construisez l'ensemble des produits vendus à Clermont et celui des produits vendus à Issoire, puis affichez les produits vendus dans les deux.
produit_clermont = set() #création d'un ensemble
produit_issoire = set()

for vente in ventes:
    produit = vente["produit"]
    magasin = vente["magasin"]

    if magasin == "Clermont":
        produit_clermont.add(produit)

    if magasin == "Issoire":
        produit_issoire.add(produit)
produits_communs = produit_clermont & produit_issoire
print("Produits Clermont :", produit_clermont)
print("Produits Issoire :", produit_issoire)
print("Produits vendus dans les deux :", produits_communs)

#Trouvez la vente au plus gros montant (avec une boucle) et affichez son identifiant.

montants = [] # liste des montants

for vente in ventes:
    montant = vente["quantite"] * vente["prix"]
    montants.append(montant) # ajouter à la liste

montant_max = max(montants)

vente_gros_montant = []

for montant in montants:
    if montant == montant_max:
        vente_gros_montant.append(montant)

print(vente_gros_montant)

# Questions de réflexion:  La partie du code que j'ai écrite plusieurs fois concerne les boucles et les conditions.



