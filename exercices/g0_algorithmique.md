# 1 Algorithme pour préparer un thé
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
# Application 0.3 - Écrire vos premiers pseudo-codes
1. Le prix TTC : lire un prix hors taxe, calculer et afficher le prix TTC (TVA 5,5 %).

Début
        lire le prix Hor taxe
     TVA <- 5.5
     Prix TTC <- Prix hors taxe (1+TVA/100)
     Affichez Prix TTC
Fin

2. Le nombre de grosses ventes : à partir d'une liste de montants, compter combien de ventes dépassent 20 €.     

Début
    Lire la liste des montants des ventes

    Compteur ← 0

    Pour chaque Montant dans la liste des ventes faire

        Si Montant >= 20 euros Alors
            Compteur ← Compteur + 1
        Fin Si

    Fin Pour

    Afficher Compteur (liste des ventes >= 20 euros)
Fin

3. La vente la plus élevée : à partir d'une liste de montants, trouver le montant maximum sans utiliser de fonction toute faite. Indice : gardez dans une variable « le plus grand vu jusqu'ici ».

Début
    Lire la liste des mentant les plus élevés

    Max montant ← premier montant de la liste

    Pour chaque montant dans la liste faire

        Si montant > max montant Alors

            Max montant ← montant

        Fin Si

    Fin Pour

    Afficher Max montant
Fin

# 1 Questions de réflexion:
1. J'ai initialisé la variable Max montant avec le premier montant de la liste des vente
Si toutes les ventes étaient négatives [-20 €, -50 €, -10 € et -30 €], le programme afficherait 0 €, car aucun montant négatif n'est supérieur à 0.
Cela donnerait un résultat incorrect, puisque le montant maximum réel est -10 €.
2. Dans le premier cas, j'ai utilisé les briques Séquence. Dans le deuxième cas, j'ai utilisé les briques Variable, Condition et Répétition. Enfin, dans le troisième cas, j'ai utilisé les briques, Variable, Condition et Répétition.
# Application 0.4 - Dessiner la livraison gratuite
# 1.  Pseudo-code
Début

    Lire montant commande
    Lire ville

    Si montant commande >= 60 euros Alors
        Frais livraison ← 0

    Sinon Si Ville = "Clermont Ferrand" Alors
        Frais livraison ← 3 euros

    Sinon
        Frais livraison ← 6,5 euro

    Fin Si

    Prix total ← montant commande + Frais livraison

    Afficher Prix Total
Fin


# 2. Le logigramme



![logigrammme](captures/logigramme.png)

# Questions de reflexion

1. Mon logigramme contient deux losanges (décisions). Ce nombre s’explique par les deux conditions à vérifier : d’abord, si le montant de la commande est supérieur ou égal à 60 €, puis, si le client habite à Clermont-Ferrand, afin de déterminer les frais de livraison.
2. Cas 1 : Riom:  Pour une commande de 75 €, la livraison est gratuite puisque le montant est supérieur à 60 €. Le prix total à payer est donc de 75 €.

Cas 2 : Clermont-Ferrand:  Pour une commande de 40 €, le montant est inférieur à 60 €. Comme le client habite à Clermont-Ferrand, les frais de livraison sont de 3 €. Le prix total à payer est donc de 43 €.

Cas 3 : Issoire:  Pour une commande de 40 €, le montant est inférieur à 60 €. Comme Issoire n'appartient pas à Clermont-Ferrand, les frais de livraison sont de 6,50 €. Le prix total à payer est donc de 46,50 €.

3. Je pense que si le nom de la ville « Clermont-Ferrand » est écrit en minuscules, le programme risque de ne pas reconnaître la ville. Cela peut entraîner un problème lors du traitement des données.

# Vérifier un algorithme avec un tableau de suivi


| Étape                    | Montant | Ville             | Frais de livraison | Prix total de commande | Total cumulé |
|--------------------------|---------|-------------------|-------------------|------------------------|--------------|
| Initialisation           | -       | -                 | -                 | -                      | 0 €          |
| Tour 1                   | 12 €    | Riom              | 6,50 €            | 18,50 €                | 18,50 €      |
| Tour 2                   | 30 €    | Clermont-Ferrand  | 3 €               | 33 €                   | 51,50 €      |
| Tour 3                   | 8 €     | Issoire           | 6,50 €            | 14,50 €                | 66 €         |
| Fin de boucle, affichage | -       | -                 | -                 | -                      | **66 €**     |

# Application 0.5 - Faire la trace d'un algorithme

1. Tableau de suivi

| Tour             | q  | Compteur | Somme |
|------------------|----|----------|-------|
| Initialisation   | -  | 0        | 0     |
| Tour 1           | 5  | 1        | 5     |
| Tour 2           | 0  | 1        | 5     |
| Tour 3           | 12 | 2        | 17    |
| Tour 4           | 3  | 3        | 20    |
| Tour 5           | 0  | 3        | 20    |
| Tour 6           | 7  | 4        | 27    |
| Fin de boucle    | -  | 4        | 27    |

2. la valeur afficher Somme/ competur = 27 / 4  = 6.75

3. Cet algorithme calcule la moyenne des quantités strictement non nulles de la liste.
 . si q > 0 Cette condition permet d'exclure les valeurs nulles du calcul afin de ne pas fausser l'analyse de la moyenne des quantités non nulles.
. Si toutes les quantités sont nulles, l'algorithme essaierait de calculer 0 / 0, ce qui correspond à une division impossible .

# 7. Exercice de validation des acquis
  
 
1. **Faux :** Une boucle qui ne s'arrête jamais entraîne une exécution infinie du programme.

2. **Faux :** Une décision dans un logigramme est représentée par un losange.

3. **Vrai :** `total ← total + 1` signifie qu'on ajoute 1 à la valeur actuelle de la variable `total`.

4. **Faux :** L'ordre des instructions est important, car un algorithme doit respecter une logique d'exécution. Une instruction exécutée avant une autre peut modifier le résultat ou provoquer une erreur si les variables ne sont pas encore initialisées.
# Partie B - Le magasin a-t-il atteint son objectif ?

1. Pseudo code

DÉBUT
    montants ← [45, 120, 30, 80]
    objectif ← 300

    chiffre_affaires ← 0
    nombre_ventes ← 0

    POUR chaque montant DE montants FAIRE

        chiffre_affaires ← chiffre_affaires + montant
        nombre_ventes ← nombre_ventes + 1

    FIN POUR

    AFFICHER "Chiffre d'affaires :", chiffre_affaires
    AFFICHER "Nombre de ventes :", nombre_ventes

    SI chiffre_affaires >= objectif ALORS

        AFFICHER "Objectif atteint"

    SINON

        manque ← objectif - chiffre_affaires
        AFFICHER "Objectif non atteint, il manque", manque, "€"

    FIN SI

FIN

2. Le logigramme magasin

![logigrammme](captures/logigramme-magasin.png)

3. Trace

| Étape           | Montant | Chiffre d'affaires | Nombre de ventes |
|-----------------|---------|--------------------|------------------|
| Initialisation  | -       | 0                  | 0                |
| Tour 1           | 45      | 45                 | 1                |
| Tour 2           | 120     | 165                | 2                |
| Tour 3           | 30      | 195                | 3                |
| Tour 4           | 80      | 275                | 4                |
| Fin de boucle    | -       | 275                | 4                |

Chiffre d'affaires : 275 €

Nombre de ventes : 4

Message affiché :

« Objectif non atteint, il manque 25 € »

# Partie C - Auto-évaluation


| **Je sais...**                              | **0 à 3** |
|---------------------------------------------|-----------|
| Identifier les entrées, les traitements et les sorties |    3       |
| Écrire un pseudo-code avec une condition    |           |2
| Écrire un pseudo-code avec une boucle       |           |2|
| Dessiner un logigramme                      |           |3|
| Faire la trace d'un algorithme              |           |2|
