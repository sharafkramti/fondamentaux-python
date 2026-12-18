#-------------Application 8.1 - Provoquer et lire des erreurs-------------
#1  écrivez une par une les lignes suivantes
#1.
#print(chiffre_affaires)
#erreur
# ule>
#    print(chiffre_affaires)
#          ^^^^^^^^^^^^^^^^
#NameError: name 'chiffre_affaires' is not defined

#2.
#int("deux")
# erreur
#ule>
#    int("deux")
#    ~~~^^^^^^^^
#ValueError: invalid literal for int() with base 10: 'deux'

#3. 
#"Total : " + 12
#erreur
#on\exercices\g8_erreurs.py", line 20, in <module>
#    "Total : " + 12
#    ~~~~~~~~~~~^~~~
#TypeError: can only concatenate str (not "int") to str

#4.
#["Riom", "Issoire"][15]
# erreur
#  File "c:\Users\hp\projets\fondamentaux-python\exercices\g8_erreurs.py", line 28, in <module>
#    ["Riom", "Issoire"][5]
#    ~~~~~~~~~~~~~~~~~~~^^^
#IndexError: list index out of range

#5.
#{"Riom": 279.1}["Clermont"]

#erreur
#on\exercices\g8_erreurs.py", line 36, in <module>
#    {"Riom": 279.1}["Clermont"]
#    ~~~~~~~~~~~~~~~^^^^^^^^^^^^
#KeyError: 'Clermont'

#6.
#open("donnees/inexistant.csv")
#erreur
#ule>
#    open("donnees/inexistant.csv")
#    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
#FileNotFoundError: [Errno 2] No such file or directory: 'donnees/inexistant.csv'

# Question de reflexion
 # la cause de l'erreur peut etre du code comme dans l'exemple 3, et peut etre aussi liée au données comme dans l'exemple 6
# le message d'erreur nous donne une information comment faire une correction

#-------------Application 8.2 - Saisie robuste--------------------

while True:
    prix = input("Entrez un prix : ")

    prix = prix.replace(",", ".")

    try:
        prix = float(prix)
        break
    except ValueError:
        print("Erreur : veuillez entrer un prix valide.")

print(f"Prix valide :{prix:.2f}")

#Question de réflexion
#isdigit() est plus simple, mais float() avec try/except est plus flexible pour traiter les prix dans un projet analyse des données

#--------- Activité de fin de guide : convertir sans planter

lignes = [
    {"id": "V010", "quantite": "5", "prix": "0.90"},
    {"id": "V012", "quantite": "", "prix": "3.50"},
    {"id": "V027", "quantite": "deux", "prix": "1.50"},
    {"id": "V036", "quantite": "6", "prix": "5,80"},
    {"id": "V040", "quantite": "3", "prix": ""},
    {"id": "V053", "quantite": "-5", "prix": "2.10"},
    {"id": "V058", "quantite": "5", "prix": "5.80"},
]

#1. Écrivez valider_prix(texte) sur le modèle de valider_quantite : prix vide refusé,
#  virgule remplacée par un point, prix inférieur ou égal à 0 refusé.

def valider_prix(texte):
    """Vérifie et convertit un prix en nombre décimal."""
 
    if texte.strip() == "":
        raise ValueError("Prix manquant")
   
    texte = texte.replace(",", ".")
    
    prix = float(texte)
    
    if prix <= 0:
        raise ValueError("Le prix doit être supérieur à 0")
    
    return prix

#2. Écrivez nettoyer_ligne(ligne) qui renvoie un dictionnaire propre avec id, quantite (int), prix (float) et montant, en utilisant les deux fonctions de validation.



def valider_quantite(texte):
    """Vérifie et convertit une quantité en entier."""

    if texte.strip() == "":
        raise ValueError("Quantité manquante")

    quantite = int(texte)

    if quantite <= 0:
        raise ValueError("La quantité doit être supérieure à 0")

    return quantite




def valider_prix(texte):
    """Vérifie et convertit un prix en nombre décimal."""

    if texte.strip() == "":
        raise ValueError("Prix manquant")

    texte = texte.replace(",", ".")

    prix = float(texte)

    if prix <= 0:
        raise ValueError("Le prix doit être supérieur à 0")

    return prix



def nettoyer_ligne(ligne):
    """Nettoie une ligne et calcule le montant de la vente."""

    quantite = valider_quantite(ligne["quantite"])

    prix = valider_prix(ligne["prix"])

    montant = round(quantite * prix, 2)

    return {"id": ligne["id"],"quantite": quantite,"prix": prix,"montant": montant}




for ligne in lignes:
    try:
        ligne_propre = nettoyer_ligne(ligne)
        print(ligne_propre)

    except ValueError as erreur:
        print(f"Ligne {ligne['id']} : Erreur - {erreur}")

#3. Parcourez lignes : ajoutez chaque ligne propre dans ventes_valides ; en cas d'erreur, ajoutez dans rejets un tuple (id, raison).


ventes_valides = []
rejets = []


for ligne in lignes:

    try:
        
        ligne_propre = nettoyer_ligne(ligne)

        
        ventes_valides.append(ligne_propre)

    except ValueError as erreur:

        
        rejets.append((ligne["id"], str(erreur)))



print("VENTES VALIDES :")

for vente in ventes_valides:
    print(vente)

print("\nREJETS :")

for rejet in rejets:
    print(rejet)


#4. Affichez le nombre de lignes valides, le CA total des lignes valides, puis la liste des rejets avec leur raison.


print("Nombre de lignes valides :", len(ventes_valides))

ca_total = 0

for vente in ventes_valides:
    ca_total += vente["quantite"] * vente["prix"]

print(f"CA total des lignes valides : {ca_total:.2f} €")


print("\nListe des rejets :")

for identifiant, raison in rejets:
    print(f"{identifiant} : {raison}")

#5. Améliorez le message pour "deux" : au lieu du message technique de Python, affichez quantité non numérique (indice : un try / except dans valider_quantite, qui relance une ValueError avec votre propre message).

def valider_quantite(texte):
    if texte.strip() == "":
        raise ValueError("quantité manquante")

    try:
        quantite = int(texte)
    except ValueError:
        raise ValueError("quantité non numérique")

    if quantite <= 0:
        raise ValueError("quantité invalide")

    return quantite

# Questions de réflexion
#1. la ligne V036 a été corriger pour la valuer de prix sera pris en compte
# si elle est rejeté on va perdre des inforamtions.
#2. il est important de compter et d'afficher les rejets
# pour faire des corrections par exemple

