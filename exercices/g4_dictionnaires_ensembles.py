# -----------------Application 4.1---------------
prix ={"Pommes": 3.20," Carottes": 2.10, "Lentilles vertes": 4.20, "Miel de montagne": 9.90} 
print(prix)
print(len(prix))
# Question de réflexion: Le dictionnaire permet d'associer directement chaque produit à son prix
#  grâce à une clé et une valeur. Il est donc plus facile de retrouver le prix d'un produit sans chercher sa position dans deux listes séparées. 
#  rend le code plus simple à lire et à gérer.

#-----------------Application 4.2----------
print(prix["Miel de montagne"])
#print (prix["Kiwi"]) #KeyError: 'Kiwi'
print(prix.get("Kiwi", 0))
montant_4kg_pommes = prix["Pommes"] * 4

print(montant_4kg_pommes)

#Si le produit n'existe pas dans le dictionnaire,
#  Python retourne 0 au lieu de provoquer une erreur.

#C'est utile lorsqu'on traite des milliers de ventes et qu'on accepte qu'un produit soit absent
#  du catalogue. Le traitement peut continuer.

#----------Application 4.3---------------
stock = {"Pommes": 40,"Carottes": 25,"Miel de montagne": 12}
stock["Jus de pomme"] = 30
stock["Jus de pomme"] = 30
stock["Pommes"] = stock["Pommes"] - 6
quantite_miel = stock.pop("Miel de montagne")
print("Quantité de miel restante :", quantite_miel)
print("Stock final :", stock)
# Questions de reflexion:
# Non, un dictionnaire ne peut pas contenir deux clés identiques. Si on ajoute deux fois « Jus de pomme », la deuxième instruction remplace la valeur de la première.
#  Le dictionnaire conserve une seule entrée pour chaque clé.

#-----------Apllication 4.4----------
ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}
print("Catégories :", list(ca_categories.keys()))
print("Montants :", list(ca_categories.values()))
total = sum(ca_categories.values())
print("Chiffre d'affaires total :", total)
categorie_max = max(ca_categories, key=ca_categories.get)
print(f"Catégorie la plus vendue :", categorie_max)
categorie_min = min(ca_categories, key=ca_categories.get)
print("Catégorie la moins vendue :", categorie_min)
part_cremerie = ca_categories["Crèmerie"] / total
print(f"Part de la Crèmerie : {part_cremerie:.1%}")

#------------------Application 4.5 - Manipuler une liste de dictionnaires------------------
ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]
ventes.append({"id": "V013", "magasin": "Clermond", "produit": "Miel de Montagne", "quantite": 7, "prix": 9.90})

ventes[0]["montant"] = ventes[0]["quantite"] * ventes[0]["prix"]

print(ventes[0])
# Question de réflexion
# 1. Elle permet de parcourir automatiquement toutes les ventes et de calculer 
# le montant de chacune sans répéter la même ligne de code

#----------Application 4.6 - Compter les valeurs distinctes-------------------------
clients = ["C12","C07","C12","C33", "C07", "C12", "C41", "C33", "C05"]
passage_en_caisse = len(clients)
print("Passage en caisse:", passage_en_caisse)
clients_uniques  = set(clients)
print (len(clients_uniques))
clients_uniques.add("C50")

print("Après ajout de C50:", clients_uniques)
print("Nombre de clients uniques:", len(clients_uniques))

clients_uniques.add("C12")

print("Après ajout de C12:", clients_uniques)
print("Nombre de clients uniques:", len(clients_uniques))

# l'ensemble contient 6 clients
clients_uniques.discard("C99")
#clients_uniques.remove("C99")
print(clients_uniques)
# Avec remove on a une erreur qui s'affiche avec discard pas d'erreur

# Question de réflexion
#Le nombre de lignes représente le nombre total d'enregistrements,
#  tandis que le nombre de valeurs distinctes représente le nombre
#  d'éléments différents sans compter les doublons.
#  Ces indicateurs sont souvent confondus parce qu'ils semblent 
#  mesurer la même activité.

#Par exemple, un magasin peut avoir 900 passages en caisse,
#  mais seulement 300 clients différents. Si le responsable confond 
#  les deux indicateurs, il risque de prendre une mauvaise décision
#  concernant le personnel ou l'organisation du magasin.

#----------Application 4.7 - Comparer deux fichiers clients---------

clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

clientele_fidele = clients_janvier.intersection(clients_fevrier)
print(clientele_fidele)
clientele_perdu = clients_fevrier.difference(clients_janvier)
print(clientele_perdu)
clientele_fevrier = clients_janvier .symmetric_difference(clients_fevrier)
clients_total = clients_janvier.union(clients_fevrier)
print("Clients différents :", len(clients_total))
taux_fidelisation = len(clientele_fidele) / len(clients_janvier) * 100
print("Taux de fidélisation :", taux_fidelisation, "%")

# Question de réflexion
A = clients_janvier - clients_fevrier
B = clients_fevrier - clients_janvier 
print(A)
print (B)
# Les deux résultats ne sont pas identiques : les valeurs communes ont été supprimées,
#  tandis que les autres ont été conservées

#----------9. Activité de fin de guide : le tableau de bord des stocks---------


stock_riom = { "Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90,"Miel de montagne": 9.90}
produits_vendus_riom = [ "Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature", "Pommes", "Jus de pomme", "Yaourt nature",  "Eau gazeuse", "Pommes"]
stock_riom["Miel de montagne"] = 10
stock_riom["Yaourt nature"] -= 5
stock_riom["Jus de pomme"] -= 8
valeur_pommes = stock_riom["Pommes"] * prix["Pommes"]
valeur_miel = stock_riom["Miel de montagne"] * prix["Miel de montagne"]
print("Valeur du stock de pommes :", valeur_pommes, "€")
print("Valeur du stock de miel :", valeur_miel, "€")
nombre_ventes = len(produits_vendus_riom)
produits_distincts = set(produits_vendus_riom)
print("Nombre de ventes :", nombre_ventes)
print("Nombre de produits différents :", len(produits_distincts))
catalogue = set(prix.keys())
vendus = set(produits_vendus_riom)
en_stock = set(stock_riom.keys())
jamais_vendus = catalogue - vendus
stock_et_vendus = en_stock & vendus
print("Produits jamais vendus :", jamais_vendus)
print("Produits en stock et vendus :", stock_et_vendus)
print("Stock final :", stock_riom)
produit_plus_stocke = max(stock_riom, key=stock_riom.get)
print("Produit le plus stocké :", produit_plus_stocke)

# Question de reflexion
#1 Pour 200 produits, il faudrait écrire environ 200 lignes de code
#  si on répète le même calcul pour chaque produit.
#Il serait donc préférable d'utiliser une boucle ou une
#  fonction pour automatiser le calcul. Cette méthode sera 
# abordée dans le guide 6.
#2 - Dictionnaire (dict) : utilisé pour le stock et les prix,
#  car chaque produit est associé à une valeur (quantité ou prix).
#  Cela permet de retrouver facilement les informations d'un produit grâce à son nom.
#- Liste (list) : utilisée pour les produits vendus, 
# car elle conserve toutes les ventes, y compris les répétitions.
#- Ensemble (set) : utilisé pour comparer les produits
#  et identifier les produits distincts, 
# car il supprime automatiquement les doublons et permet 
# de faire des opérations comme l'union, l'intersection et 
# la différence.