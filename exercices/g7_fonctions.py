#---------Application 7.1 - Vos premières fonctions----------
#1.Écrivez appliquer_remise(montant, taux=10) qui renvoie le montant après remise, arrondi à 2 décimales. Testez avec 59.40 (taux par défaut) et avec 59.40 et un taux de 25.
def appliquer_remise(montant, taux = 10):
    remise = (montant * taux) /100
    prix_avec_remise = montant - remise
    return round((prix_avec_remise),2)
#print(appliquer_remise(59.40)) le prix avec remise est de 53.46
print(appliquer_remise(59.40, 25)) # prix avec remise avec taux de 25 % = 44.55

#2. Écrivez nettoyer_texte(texte) qui renvoie le texte sans espaces autour et avec une majuscule au début (guide 2). Testez avec "  riom " et "MIEL DE MONTAGNE".
def nettoyer_texte(texte):
    texte = texte.strip()
    texte = texte.capitalize()
    return texte

print(nettoyer_texte("  riom ")) 
print(nettoyer_texte("MIEL DE MONTAGNE"))

# Écrivez evolution(avant, apres) qui renvoie l'évolution en pourcentage entre deux valeurs. Testez avec 377.5 et 412.0.
def evolution(avant, apres):
    return ((apres - avant)/ avant) *100
print (evolution(377.5, 412.0)) # pourcentage d'evolution est de 9.13 %

# Question de réflexion: Les lignes que j'ai réussi à remplacer par une
#  fonction se trouvent dans l'application 2.5 du guide 2.

#-------------Application 7.2 - return ou print---------------
#1.Écrivez statut_objectif(ca, objectif) qui renvoie "atteint", "presque atteint" (au moins 90 %) ou "non atteint" (guide 5)

def statut_objectif(ca, objectif):
    if ca >= objectif:
        return "atteint"
    elif ca >= objectif * 0.9:
        return "presque atteint"
    else:
        return "non atteint"
#print(statut_objectif(279.10, 300))

#2.Appelez-la pour les trois magasins : Clermont (377.50 ; objectif 350), Riom (279.10 ; 300), Issoire (276.50 ; 320), et affichez une phrase pour chacun.
Clermont = statut_objectif(377.50, 350)
Riom = statut_objectif(279.10, 300)
Issoire = statut_objectif(276.50, 320)

print(f"Clermont objectif: {Clermont}")
print(f"Riom objectif: {Riom}")
print(f"Issoire objectif: {Issoire}")

#3.Comptez combien de magasins ont le statut "atteint" en réutilisant le résultat de la fonction.
n_statut_atteint = 0
if Clermont ==  "atteint":
    n_statut_atteint += 1
if Riom == "atteint":
 n_statut_atteint += 1
if Issoire == "atteint":
 n_statut_atteint += 1
print(n_statut_atteint)
# nombre de statut atteint = 1
# Questions de réflexion :
# 1.si je remplace return par print la question 3 ne fonctionne pas encore parce que return 
# renvoie une valeur au programme, qui peut la ranger dans une variable et la réutiliser.
# et print affiche une valeur à l'écran, pour un humain. La valeur est ensuite perdue.
# 2. return la plus réutilisable parce que la veleur est rangé dans une variable

#----------Application 7.3 - Observer la portée--------
TVA = 5.5

def prix_ttc(prix_ht):
    montant_tva = prix_ht * TVA / 100
    return prix_ht + montant_tva

print(prix_ttc(20))
print(TVA)
#1.Copiez l'exemple ci-dessus, puis ajoutez print(montant_tva) à la fin. Lisez l'erreur et notez-la en commentaire.

#print(montant_tva)

# erreur: NameError: name 'montant_tva' is not defined
#2. Créez une variable total = 0 en dehors d'une fonction, puis une fonction qui fait total = 100 à l'intérieur. Appelez-la puis affichez total. Que vaut-il ?
total = 0
def somme():
     total = 100
     #return total
     somme()
print (total)
# total vaut 0
# Question de réflexion: 
# Parce que la fonction travaille avec sa propre variable total.
#  Elle ne touche pas au total hors de la fonction.

#------Application 7.4 - Fonctions de regroupement--------
#1. Écrivez compter_par(ventes, cle) qui renvoie le nombre de ventes par groupe.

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

def compter_par(ventes, cle):
    resultats = {}

    for vente in ventes:
        groupe = vente[cle]

        if groupe in resultats:
          
         resultats[groupe] += 1
        else:
          resultats[groupe] = 1

        return resultats

#2. Écrivez valeurs_distinctes(ventes, cle) qui renvoie l'ensemble des valeurs distinctes d'une colonne.
def valeurs_distinctes(ventes, cle):
    resultats = set()

    for vente in ventes:
     resultats.add(vente[cle])

    return resultats
#3. Testez-les sur la liste ventes de l'activité du guide 6 (copiez-la) avec les clés "magasin", "jour" et "produit".
print(compter_par(ventes, "magasin"))
print(valeurs_distinctes(ventes, "magasin"))

print(compter_par(ventes, "jour"))
print(valeurs_distinctes(ventes, "jour"))

print(compter_par(ventes, "produit"))
print(valeurs_distinctes(ventes, "produit")) 

#Question de reflexion: 
# le calcul par jour a couté une ligne par rapport a celle dans le guide 6 c'est beaucoup moin

#--------9. Activité de fin de guide : la boîte à outils d'analyse---------


# 1. calculer_montant(quantite, prix) : renvoie le montant arrondi à 2 décimales.
def calculer_montant(quantite, prix):
    """Calcule le montant d'une vente arrondi à 2 décimales."""
    montant = quantite * prix
    return round(montant, 2)

# 2. ajouter_montants(ventes) : ajoute la clé "montant" à chaque vente (en utilisant calculer_montant) et renvoie la liste.
def ajouter_montants(ventes):
    """Ajoute la clé montant à chaque vente et retourne la liste."""
    for vente in ventes:
        vente["montant"] = calculer_montant(vente["quantite"], vente["prix"])
    return ventes


# 3. ca_total(ventes) et ca_par(ventes, cle) : comme dans la section 7.
def ca_total(ventes):
    """Calcule le chiffre d'affaires total des ventes."""
    total = 0
    for vente in ventes:
        total += vente["montant"]
    return round(total, 2)


def ca_par(ventes, cle):
    """Calcule le chiffre d'affaires regroupé selon une clé."""
    resultats = {}

    for vente in ventes:
        valeur = vente[cle]
        montant = vente["montant"]

        if valeur in resultats:
            resultats[valeur] += montant
        else:
            resultats[valeur] = montant

    return resultats


# 4. top(dictionnaire, n=3) : renvoie la liste des n couples (clé, valeur) les plus élevés, triés par valeur décroissante (recette du guide 6). 
def top(dictionnaire, n=3):
    """ renvoie la liste des n couples (clé, valeur) les plus élevés,"""
    classement = sorted(dictionnaire.items(),key=lambda element: element[1],reverse=True)

    return classement[:n]

# 5. statut_objectif(ca, objectif) : comme dans l'application 7.2.
def statut_objectif(ca, objectif):
    """Détermine si l'objectif est atteint, presque atteint ou non atteint."""

    if ca >= objectif:
        return "atteint"
    elif ca >= objectif * 0.90:
        return "presque atteint"
    else:
        return "non atteint"

# 6. afficher_rapport(ventes, objectifs) : affiche le CA total, le CA par magasin avec le statut de chaque magasin, et le top 3 des produits.
def afficher_rapport(ventes, objectifs):
    """Affiche le CA total, le CA par magasin et le top 3 des produits."""
    
    total = ca_total(ventes)
    print(f"CA total : {total:.2f} €")

    
    ca_magasin = ca_par(ventes, "magasin")

    for magasin, ca in ca_magasin.items():
        objectif = objectifs[magasin]
        statut = statut_objectif(ca, objectif)

        print(f"{magasin} : {ca:.2f} € ({statut})")

    # Top 3 des produits
    print("\nTop 3 des produits :")

    ca_produit = ca_par(ventes, "produit")
    classement = top(ca_produit, 3)

    for produit, montant in classement:
        print(f"{produit} : {montant:.2f} €")


# 7. main() : crée la liste des ventes et le dictionnaire objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}, appelle les fonctions dans l'ordre, puis appelez main() en bas du fichier.
def main():
    """Crée la liste des ventes"""

    objectifs = {"Clermont": 120,"Riom": 28,"Issoire": 80}

    # Appeler les fonctions dans l'ordre
    ajouter_montants(ventes)

    afficher_rapport(ventes, objectifs)
main()

# Questions de réflexion:
# Schéma des appels de fonctions :
#1. la fonction afficher rapport
# afficher_rapport()
#       |
#       |----> ca_total()
#       |
#       |----> ca_par()
# Oui elle rassemble à un algorithme du guide 0

#2. si la direction veut le chiffre d'affaires par catégorie on fait l'appel a la fonction 
# ca_par, on ajoute une ligne.

#3. La fonction compter par me semble la plus utile pour un futur projet
#  car elle permet de regrouper et de compter les données selon différents critères.
