#--------Application3.1---------
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme_"]
quantites = [6, 2, 3, 8]
print(type(produits))
print(len(produits))
print(type(quantites))
print(len(quantites))
# Question de réflexion: Si on supprime un élément d'une seule liste, les correspondances entre les produits
#  et les quantités seront décalées. Par exemple, si on supprime « Carottes » de la liste des produits, la quantité 2 ne correspondra plus au bon produit.

# ----------------Application 3.2---------------
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
print(ca_journalier[2])
print(ca_journalier[-3:])
print(ca_journalier[-1])
print(jours[-1].capitalize(), ":", ca_journalier[-1], "€")

# jours[2] et ca_journalier[2] concernent le même jour parce que les deux listes ont le même ordre.
#  L'index 2 correspond à mercredi dans la première liste et à 71.2 € dans la deuxième.

#Cela suppose que les deux listes ont été construites dans le même ordre
#  et qu'elles possèdent le même nombre d'éléments.

#-----------Application 3.3-------------
rayon = ["Pommes", "Carottes", "Lentilles vertes"]
rayon.append("Miel de montagne")
print("Étape 1 :", rayon)
rayon.insert(1, "Fromage de chèvre")
print("Étape 2 :", rayon)
rayon[2] = "Carottes bio"
print("Étape 3 :", rayon)
rayon.remove("Lentilles vertes")
print("Étape 4 :", rayon)
produit_retire = rayon.pop()
print("Étape 5 :", rayon)
print("Produit retiré :", produit_retire)

#Questions de réflexion
#J'ai utilisé la méthode index() pour trouver 
# la position de « Carottes » dans la liste.
print(rayon.index("Carottes bio"))
#print(rayon.remove("Kiwi"))

#Si on utilise rayon.remove("Kiwi"), Python affiche une erreur ValueError, 
# car le produit « Kiwi » n'existe pas dans la liste.
#--------Application 3.4------------
montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
ordre_croissant =  sorted(montants)
print(ordre_croissant)
montants.sort(reverse=True)
print(montants)
print(montants[:3])
print(23.2 in montants)
print(montants.index(23.2))

# Questions de réflexion
# sort() trie directement la liste originale, mais ne retourne aucune valeur.
#  C'est pourquoi print(ventes.sort()) affiche None.
#Si on écrit ventes = ventes.sort(), on remplace la liste par None et on perd les données.
#Pour éviter cette erreur, il faut utiliser ventes.sort() pour trier la liste ou sorted(ventes) pour créer une copie triée.

#------------ Application 3.5-----------
quantites = [4, 2, 5, 2, 6, 2, 8, 1]

print("Nombre de ventes :", len(quantites))
print("Quantité totale :", sum(quantites))
print("Quantité moyenne :", round(sum(quantites) / len(quantites), 2))
print("Quantité minimale :", min(quantites))
print("Quantité maximale :", max(quantites))
print("Ventes de 2 articles :", quantites.count(2))
quantites_triees = sorted(quantites)
mediane = (quantites_triees[3] + quantites_triees[4]) / 2
print("Liste triée :", quantites_triees)
print("Médiane :", mediane)
# Questions de réflexion
# 1. la moyenne = 3.75 et la mediane = 3

quantites = [4, 2, 5, 2, 6, 2, 8, 1]

quantites.append(60)

moyenne = sum(quantites) / len(quantites)

quantites_triees = sorted(quantites)
mediane = (quantites_triees[4] + quantites_triees[5]) / 2

print("Nouvelle moyenne :", round(moyenne, 2))
print("Nouvelle médiane :", mediane)
 # la nouvelle moyenne = 10 et la nouvelle medianne = 4.5

 # Au départ, la moyenne (3,75) et la médiane (3) sont proches.
 #  Après l'ajout d'une vente exceptionnelle de 60 articles, 
 # la moyenne passe à 10 et la médiane à 4,5. 
 # La moyenne a le plus bougé, car elle est fortement influencée par les valeurs exceptionnelles.

 #-----------Application 3.6--------------
arrivage_lundi = ["Pommes", "Carottes"]
arrivage_mardi = ["Miel de montagne", "Pommes"]
arrivages = arrivage_lundi + arrivage_mardi
print(arrivages)
print(", ".join(arrivages))
print(arrivages.count("Pommes"))
# Pommes apparait 2 fois
#-----------Application 3.7-----------
magasin = ("Issoire", "63500", 2019)
nom, code_postal, annee_ouverture = magasin
print(f"Le magasin {nom}, situé au code postal {code_postal}, a ouvert en {annee_ouverture}.")
#magasin[2] = 2022
#    magasin[2] = 2022
#    ~~~~~~~^^^
#TypeError: 'tuple' object does not support item assignment

scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print("Nombre de notes 4 :", scores_satisfaction.count(4))
print("Index du premier 5 :", scores_satisfaction.index(5))
moyenne = sum(scores_satisfaction) / len(scores_satisfaction)
print("Note moyenne :", moyenne)

# Questions de réflexion
# 1 Cette erreur est utile lorsqu'on veut protéger des données qui ne doivent pas être modifiées accidentellement. Par exemple, l'année d'ouverture d'un magasin ou son code postal. 
# Le tuple garantit que ces informations restent inchangées.
# 2 Non, le déballage ne fonctionne pas avec deux variables seulement,
#  car le tuple contient trois éléments. Python affiche une erreur ValueError parce que le nombre de variables ne correspond pas au nombre d'éléments du tuple.

#--------------- Activité de fin de guide : les ventes de la semaine------------


semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")
total1 = sum(semaine_1)
total2 = sum(semaine_2)
evolution = (total2 - total1) / total1
print("Total semaine 1 :", total1)
print("Total semaine 2 :", total2)
print(f"Évolution : {evolution:.1%}")
meilleur = max(semaine_2)
indice = semaine_2.index(meilleur)
jour_meilleur = jours[indice]
print("Meilleur chiffre d'affaires :", meilleur)
print("Jour correspondant :", jour_meilleur)
analyse = list(semaine_2)
analyse[3] = 66.0
print("Liste corrigée :", analyse)
analyse.append(35.5)
print("Après ajout du dimanche :", analyse)
plus_petite = min(analyse)
analyse.remove(plus_petite)
moyenne = sum(analyse) / len(analyse)
print("Après suppression :", analyse)
print("Moyenne :", moyenne)
meilleurs_trois = sorted(analyse, reverse=True)[:3]
print("Les trois meilleurs chiffres :", meilleurs_trois)
jours_ligne = "-".join(jours)
print(jours_ligne)
# questions de reflexion:
# 1 On a fait la correction dans une copie parce qu'un tuple est une structure de données non modifiable en Python.
#  Garder la donnée brute permet de conserver les valeurs originales, de pouvoir les comparer avec les données corrigées et d'éviter de perdre les informations de départ.
# 2 C'est justifié si la plus petite valeur correspond à une erreur de mesure ou à une valeur anormale qui ne représente pas la réalité.
#En revanche, c'est trompeur si on supprime une valeur uniquement pour augmenter la moyenne ou obtenir un résultat plus favorable,
#  sans justification.