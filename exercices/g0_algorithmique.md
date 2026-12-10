# Algorithme pour préparer un thé
1. Avoir une cuisinière ou une bouilloire pour chauffer l’eau.
2. Préparer un récipient pour faire bouillir l’eau, par exemple une théière.
3. Mettre le thé dans l’eau bouillante.
4. Laisser infuser pendant quelques minutes.
5. Verser le thé dans une tasse.
6. Ajouter du sucre selon votre goût, puis mélanger.

# Pour les étapes d'Alexandre : les parties ambiguës

1. Quelle quantité d'eau faut-il mettre dans la bouilloire
2. Comment allumer la bouilloire 
3. Quelle taille de tasse faut-il utiliser 
4. Quel type de thé faut-il choisir 
5. Quelle température l'eau doit-elle atteindre,  Comment savoir si elle est suffisamment chaude 
6. Quelle quantité de sucre faut-il ajouter 
7. Quelle quantité de lait faut-il ajouter 
# Que se passe-t-il si on inverse deux étapes (par exemple « verser l'eau » et « faire bouillir l'eau ») 

Si on inverse deux étapes dans la préparation du thé, cela peut provoquer une erreur dans le l'algorithme et empêcher d'obtenir le résultat attendu.

# Votre algorithme fonctionne-t-il s'il n'y a plus de sachet de thé ? Qu'ajouteriez-vous ?
Non, l'algorithme ne fonctionne pas correctement s'il n'y a plus de sachet de thé, car il ne prévoit pas cette situation.
1. il faut ajouter une condition pour vérifier la disponibilité du thé avant la préparation
2. Si aucun sachet n'est disponible : acheter une autre boîte de thé ou choisir un autre type de thé.
# 2 Entrées, traitement, sorties
1. Calculer le prix TTC d'un produit à partir de son prix hors taxe (TVA à 5,5 %).

| Element | contenu |
|---|---|
| entrées | prix hors taxe, taux de tva |
| traitement | prix_hors taxe + prix hors taxe * taux de tva |
| sortie | prix ttc |

2. Trouver le produit le plus vendu de la semaine dans une liste de ventes.

| Element | contenu |
|---|---|
| entrées | Liste des produits vendus par semaine avec le nom de chaque produit. |
| traitement | Quantité maximale vendue pour chaque produit par semaine. |
| sortie | Produit le plus vendu. | 

3. Dire si un magasin a atteint son objectif de chiffre d'affaires du mois.

| Element | contenu |
|---|---|
| entrées | Chiffre d'affaires réalisé pendant le mois et chiffre d'affaires fixé comme objectif.  |
| traitement | Chiffre d'affaires réalisé − chiffre d'affaires objectif.|
| sortie |Si la valeur est positive ou nulle, l'objectif est atteint. Sinon, il y a un déficit. |

# Question de réflexion  : dans le besoin n° 2, de quelle information avez-vous besoin pour chaque vente ? Qu'est-ce qui pourrait poser problème dans les données réelles ?
1. Pour chaque vente, j'ai besoin de connaître les données d'entrée et de comprendre l'objectif attendu (la sortie) afin de déterminer le traitement à effectuer.
2. Dans le cas des données réelles, je pense que la taille et la qualité des données, ainsi que les traitements à effectuer, peuvent poser des problèmes.