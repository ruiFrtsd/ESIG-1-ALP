

Aller au contenu
Utiliser Messagerie @eduge.ch - DIP - Genève avec un lecteur d'écran
1 sur 274
dasdasdasdad
Boîte de réception

YOHAN YOHAN.FRMMH
Pièces jointes
08:59 (il y a 7 minutes)
À moi


 Une pièce jointe
  •  Analysé par Gmail
Boite_algo.py
100 %
# ============================================================
# ALP - Boîte à algorithmes pour l'épreuve regroupée de janvier
#
# Objectif :
#     Avoir sous la main tous les algorithmes utiles : listes,
#     listes parallèles, tableaux 2D, dictionnaires, chaînes,
#     slicing, saisie et affichage. Tous testés dans Python.
#
# Comment s'en servir :
#     1. Lance ce fichier (F5) : main() montre le résultat de
#        chaque fonction.
#     2. Pendant l'épreuve, copie la fonction dont tu as besoin,
#        puis RENOMME-la et adapte ses paramètres aux données
#        de l'énoncé (on ne modifie pas le code fourni).
#
# Règles respectées partout :
#     Tout est écrit avec des boucles : aucune fonction interdite.
#     Seulement ce qui est vu au cours (séries 1 à 14).
#     « in » seulement dans un « for ... in ... » ou avec un
#     dictionnaire. Rien en dur. Seules variables globales : les
#     constantes. Pas de boucle dans une boucle : une fonction
#     par boucle. Une fonction renvoie, la procédure range le
#     résultat puis affiche.
# ============================================================

# Nom et prénom: Frommherz Yohan

# Imports

# Constantes (données d'exemple pour les tests de main)
NOTES = [4.5, 6.0, 3.0, 5.5, 3.0]
NOMS = ["Ana", "Ben", "Cléo", "Dan", "Eva"]
SEUIL = 4

TABLEAU = [
    [4.5, 5.0, 3.5, 6.0],     # ligne 0
    [6.0, 4.0, 5.5, 2.0],     # ligne 1
    [3.0, 4.5, 4.0, 5.0],     # ligne 2
]

DICO = {"Ana": 5, "Ben": 4, "Cléo": 5, "Dan": 3}
DCT_MORCEAU_ARTISTE = {"Titre A": "Gaël", "Titre B": "Masego", "Titre C": "Gaël"}
LST_MORCEAUX = ["Titre A", "Titre B", "Titre C"]
TAB_MINUTES = [
    [10, 20, 30],             # Titre A
    [5, 5, 5],                # Titre B
    [40, 0, 10],              # Titre C
]
DCT_CIRCUIT_VERS_COL = {"Circuit Mario": 0, "Plaines Yoshi": 1, "Rainbow Road": 2}

# Codes du type Mario Kart : 0 = KO, 1 = disqualifié, plus de 1 = un temps
KO = 0
DQ = 1

# Paliers du type « statut de fan »
PALIER_MEGA = 6000
PALIER_SUPER = 4000
PALIER_AMATEUR = 2000

PAS_TROUVE = -1

# Procédures et fonctions


# ============================================================
# 1. LISTES : CALCULS
# ============================================================

def somme(liste):
    # total = 0 AVANT la boucle, on ajoute chaque valeur
    total = 0
    for valeur in liste:
        total = total + valeur
    return total

def moyenne(liste):
    # attention : liste vide -> division par 0
    return somme(liste) / len(liste)

def nb_au_moins(liste, seuil):
    # compter ceux qui respectent une condition
    nb = 0
    for valeur in liste:
        if valeur >= seuil:
            nb = nb + 1
    return nb

def plus_grand(liste):
    # on suppose que la 1re est la plus grande, puis on compare
    grand = liste[0]
    for valeur in liste:
        if valeur > grand:
            grand = valeur
    return grand

def plus_petit(liste):
    # la même chose avec < : on garde le plus petit
    petit = liste[0]
    for valeur in liste:
        if valeur < petit:
            petit = valeur
    return petit

def position_plus_grand(liste):
    # on garde la POSITION : liste[pos] = la valeur, NOMS[pos] = le nom
    pos = 0
    for i in range(len(liste)):
        if liste[i] > liste[pos]:
            pos = i
    return pos

def position_plus_petit(liste):
    # la position du plus petit
    pos = 0
    for i in range(len(liste)):
        if liste[i] < liste[pos]:
            pos = i
    return pos


# ============================================================
# 2. LISTES : CHERCHER, GARDER, CONSTRUIRE
# ============================================================

def est_present(liste, cherche):
    # remplace « cherche in liste » (interdit hors d'un for)
    for valeur in liste:
        if valeur == cherche:
            return True
    return False

def position_de(liste, cherche):
    # la position d'une valeur ; PAS_TROUVE (-1) si elle n'y est pas
    for i in range(len(liste)):
        if liste[i] == cherche:
            return i
    return PAS_TROUVE

def valeurs_au_moins(liste, seuil):
    # garder certains éléments dans une NOUVELLE liste
    resultat = []
    for valeur in liste:
        if valeur >= seuil:
            resultat.append(valeur)
    return resultat

def positions_de(liste, cherche):
    # toutes les positions d'une valeur (pour retrouver tous les noms)
    resultat = []
    for i in range(len(liste)):
        if liste[i] == cherche:
            resultat.append(i)
    return resultat

def tous_au_moins(liste, seuil):
    # False dès qu'un seul ne respecte pas
    for valeur in liste:
        if valeur < seuil:
            return False
    return True

def sans_doublons(liste):
    # chaque élément une seule fois (ex. : chaque artiste une fois)
    resultat = []
    for valeur in liste:
        if not est_present(resultat, valeur):
            resultat.append(valeur)
    return resultat

def liste_inversee(liste):
    # on part de la dernière position et on descend jusqu'à 0
    resultat = []
    for i in range(len(liste) - 1, -1, -1):
        resultat.append(liste[i])
    return resultat


# ============================================================
# 3. LISTES PARALLÈLES (même position = même élément)
# ============================================================

def nom_du_meilleur(noms, valeurs):
    # la position du plus grand donne le nom dans l'autre liste
    pos = position_plus_grand(valeurs)
    return noms[pos]

def noms_au_moins(noms, valeurs, seuil):
    # les noms dont la valeur respecte la condition
    resultat = []
    for i in range(len(valeurs)):
        if valeurs[i] >= seuil:
            resultat.append(noms[i])
    return resultat

def afficher_paires(noms, valeurs):
    # afficher nom et valeur, une ligne par élément
    for i in range(len(noms)):
        print(f"- {noms[i]} : {valeurs[i]}")


# ============================================================
# 4. TABLEAUX 2D (liste de listes : tableau[ligne][colonne])
# ============================================================
# Une ligne est déjà une liste : tableau[i]
# len(tableau) = nombre de lignes, len(tableau[0]) = nombre de colonnes

def colonne(tableau, j):
    # j fixe, i avance : on FABRIQUE la colonne
    resultat = []
    for i in range(len(tableau)):
        resultat.append(tableau[i][j])
    return resultat

def total_ligne(tableau, i):
    # une ligne est déjà une liste : somme(tableau[i])
    return somme(tableau[i])

def total_colonne(tableau, j):
    # on fabrique la colonne, puis on l'additionne
    return somme(colonne(tableau, j))

def total_tableau(tableau):
    # la 2e boucle est cachée dans somme() : pas de boucle imbriquée
    total = 0
    for i in range(len(tableau)):
        total = total + somme(tableau[i])
    return total

def totaux_lignes(tableau):
    # une liste : le total de chaque ligne
    resultat = []
    for i in range(len(tableau)):
        resultat.append(somme(tableau[i]))
    return resultat

def moyennes_lignes(tableau):
    # une liste : la moyenne de chaque ligne
    resultat = []
    for i in range(len(tableau)):
        resultat.append(moyenne(tableau[i]))
    return resultat

def moyennes_colonnes(tableau):
    # une liste : la moyenne de chaque colonne
    resultat = []
    for j in range(len(tableau[0])):
        resultat.append(moyenne(colonne(tableau, j)))
    return resultat

def ligne_du_plus_grand_total(tableau):
    # ex. : le morceau le plus écouté sur l'année
    return position_plus_grand(totaux_lignes(tableau))

def nb_dans_ligne_au_dessus(tableau, i, seuil):
    # ex. : courses terminées = temps plus grand que DQ
    nb = 0
    for valeur in tableau[i]:
        if valeur > seuil:
            nb = nb + 1
    return nb

def premiere_colonne_au_dessus(tableau, i, seuil):
    # la 1re colonne de la ligne i qui dépasse le seuil, sinon PAS_TROUVE
    for j in range(len(tableau[i])):
        if tableau[i][j] > seuil:
            return j
    return PAS_TROUVE

def moyenne_colonne_si(tab_valeurs, tab_condition, j, seuil):
    # moyenne de la colonne j de tab_valeurs, en ne gardant que
    # les lignes où tab_condition dépasse le seuil (ex. : objets
    # des pilotes qui ont terminé) ; 0 si personne
    total = 0
    nb = 0
    for i in range(len(tab_valeurs)):
        if tab_condition[i][j] > seuil:
            total = total + tab_valeurs[i][j]
            nb = nb + 1
    if nb == 0:
        return 0
    return total / nb

def ligne_produits(i, nb_colonnes):
    # une ligne de la table de Pythagore : i*0, i*1, i*2...
    resultat = []
    for j in range(nb_colonnes):
        resultat.append(i * j)
    return resultat

def creer_table(nb_lignes, nb_colonnes):
    # fabriquer un tableau 2D, une ligne à la fois
    tableau = []
    for i in range(nb_lignes):
        tableau.append(ligne_produits(i, nb_colonnes))
    return tableau

def afficher_ligne(ligne):
    # une ligne sur une seule ligne de la console :
    # end=" " remplace le retour à la ligne par un espace
    for valeur in ligne:
        print(valeur, end=" ")
    print()

def afficher_tableau(tableau):
    # afficher le tableau ligne par ligne (une fonction par boucle)
    for i in range(len(tableau)):
        afficher_ligne(tableau[i])


# ============================================================
# 5. DICTIONNAIRES
# ============================================================

def afficher_valeur(d, cle):
    # lire sans planter : on teste la clé d'abord
    if cle in d:
        print(f"{cle} : {d[cle]}")
    else:
        print(f"{cle} est inconnu")

def somme_valeurs(d):
    total = 0
    for valeur in d.values():
        total = total + valeur
    return total

def cle_plus_grande_valeur(d):
    # 1er tour : meilleure_cle vide -> on prend la 1re clé
    # (le test meilleure_cle == "" vient EN PREMIER, sinon d[""] plante)
    meilleure_cle = ""
    for cle in d:
        if meilleure_cle == "" or d[cle] > d[meilleure_cle]:
            meilleure_cle = cle
    return meilleure_cle

def cle_plus_petite_valeur(d):
    # la clé de la plus petite valeur (même idée avec <)
    petite_cle = ""
    for cle in d:
        if petite_cle == "" or d[cle] < d[petite_cle]:
            petite_cle = cle
    return petite_cle

def nb_valeurs_egales(d, x):
    # combien de valeurs sont égales à x
    nb = 0
    for valeur in d.values():
        if valeur == x:
            nb = nb + 1
    return nb

def compte_par_valeur(d):
    # dictionnaire de comptage : valeur -> combien de fois
    resultat = {}
    for valeur in d.values():
        if valeur in resultat:
            resultat[valeur] = resultat[valeur] + 1
        else:
            resultat[valeur] = 1
    return resultat

def cumul_par_groupe(lst_elements, tab_valeurs, dct_groupe):
    # ex. : minutes par artiste. Pour chaque élément (ligne i),
    # on trouve son groupe et on ajoute le total de sa ligne
    resultat = {}
    for i in range(len(lst_elements)):
        groupe = dct_groupe[lst_elements[i]]
        total = somme(tab_valeurs[i])
        if groupe in resultat:
            resultat[groupe] = resultat[groupe] + total
        else:
            resultat[groupe] = total
    return resultat

def cle_de_valeur(d, valeur_cherchee):
    # retrouver la clé à partir de la valeur (n° de colonne -> nom)
    for cle in d:
        if d[cle] == valeur_cherchee:
            return cle
    return ""

def cles_avec_valeur(d, valeur_cherchee):
    # toutes les clés qui ont cette valeur (ex. : les ex aequo)
    resultat = []
    for cle in d:
        if d[cle] == valeur_cherchee:
            resultat.append(cle)
    return resultat

def valeur_existe(d, x):
    # True si au moins une valeur vaut x
    for valeur in d.values():
        if valeur == x:
            return True
    return False

def dico_depuis_listes(cles, valeurs):
    # deux listes parallèles -> un dictionnaire
    d = {}
    for i in range(len(cles)):
        d[cles[i]] = valeurs[i]
    return d

def resultat_plus_grand(d):
    # une fonction qui renvoie un DICTIONNAIRE comme résultat
    cle = cle_plus_grande_valeur(d)
    return {"nom": cle, "valeur": d[cle]}

def taille_par_cle(d):
    # dictionnaire de listes -> nombre d'éléments par clé
    resultat = {}
    for cle in d:
        resultat[cle] = len(d[cle])
    return resultat


# ============================================================
# 6. CHAÎNES DE CARACTÈRES (une chaîne ne se modifie pas)
# ============================================================

def nb_caractere(texte, car):
    # combien de fois un caractère apparaît
    nb = 0
    for c in texte:
        if c == car:
            nb = nb + 1
    return nb

def nb_majuscules(texte):
    # compter avec une question isupper()
    nb = 0
    for c in texte:
        if c.isupper():
            nb = nb + 1
    return nb

def est_dans(car, groupe):
    # remplace « car in groupe » avec une boucle
    for c in groupe:
        if c == car:
            return True
    return False

def texte_inverse(texte):
    # on colle chaque lettre DEVANT
    resultat = ""
    for c in texte:
        resultat = c + resultat
    return resultat

def texte_remplace(texte, ancien, nouveau):
    # sans replace : on reconstruit
    resultat = ""
    for c in texte:
        if c == ancien:
            resultat = resultat + nouveau
        else:
            resultat = resultat + c
    return resultat

def sans_espaces(texte):
    # garder tout sauf les espaces
    resultat = ""
    for c in texte:
        if c != " ":
            resultat = resultat + c
    return resultat

def est_palindrome(texte):
    # on compare chaque lettre avec celle d'en face
    for i in range(len(texte) // 2):
        if texte[i] != texte[len(texte) - 1 - i]:
            return False
    return True


# ============================================================
# 7. SLICING (tranches) : sequence[debut:fin]
# ============================================================
# De « debut » jusqu'AVANT « fin ». Marche sur les chaînes ET les listes.
#     mot = "python"           liste = [10, 20, 30, 40, 50]
#     mot[1:4]  -> "yth"       liste[1:4]  -> [20, 30, 40]
#     mot[:2]   -> "py"        liste[:2]   -> [10, 20]   (le début)
#     mot[2:]   -> "thon"      liste[2:]   -> [30, 40, 50] (jusqu'à la fin)
#     mot[-1]   -> "n"         liste[-1]   -> 50         (le dernier)
#     mot[len(mot) - 3:] -> "hon"   (les 3 derniers)
# Une tranche crée une NOUVELLE chaîne/liste : l'originale ne change pas.

def debut(sequence, n):
    # les n premiers éléments (ou lettres)
    return sequence[:n]

def fin(sequence, n):
    # les n derniers
    return sequence[len(sequence) - n:]

def sauf_premier(sequence):
    # tout sauf le premier élément
    return sequence[1:]

def premiere_moitie(sequence):
    # si impair : la petite moitié (7 // 2 = 3)
    return sequence[:len(sequence) // 2]

def ajoute_au_milieu(s1, s2):
    # on coupe s1 en deux et on glisse s2 au milieu
    # si impair : la plus grande partie au début (7 lettres -> 4 + 3)
    milieu = (len(s1) + 1) // 2
    return s1[:milieu] + s2 + s1[milieu:]

def morceau_de_ligne(tableau, i, j_debut, j_fin):
    # un morceau de ligne d'un tableau 2D (ex. : les mois 0 à 2)
    return tableau[i][j_debut:j_fin]


# ============================================================
# 8. SAISIE ET AFFICHAGE
# ============================================================

def saisie_entier(message, minimum, maximum):
    # on redemande tant que la saisie est hors limites
    nombre = int(input(message))
    while nombre < minimum or nombre > maximum:
        print(f"Erreur : entre {minimum} et {maximum}")
        nombre = int(input(message))
    return nombre

def texte_resultat(temps):
    # un code -> le texte à afficher (style Mario Kart)
    if temps == KO:
        return "KO"
    elif temps == DQ:
        return "DQ"
    return f"{temps}s"

def statut(minutes):
    # des paliers : on teste du plus grand au plus petit
    if minutes > PALIER_MEGA:
        return "Tu es méga fan"
    elif minutes >= PALIER_SUPER:
        return "Tu es super fan"
    elif minutes >= PALIER_AMATEUR:
        return "Tu es amateur"
    return "Tu peux mieux faire"

def afficher_dico(d):
    # une clé par ligne
    for cle in d:
        print(f"{cle} : {d[cle]}")


# Procédure main() : montre le résultat de chaque fonction
def main():
    print("--- 1. Listes : calculs ---")
    print(f"NOTES = {NOTES}")
    print("somme :", somme(NOTES))
    print("moyenne :", round(moyenne(NOTES), 1))
    print("nb_au_moins 4 :", nb_au_moins(NOTES, SEUIL))
    print("plus_grand :", plus_grand(NOTES), "| plus_petit :", plus_petit(NOTES))
    print("position_plus_grand :", position_plus_grand(NOTES), "| position_plus_petit :", position_plus_petit(NOTES))

    print("\n--- 2. Listes : chercher, garder, construire ---")
    print("est_present 5.5 :", est_present(NOTES, 5.5))
    print("position_de 3.0 :", position_de(NOTES, 3.0), "| de 2.0 :", position_de(NOTES, 2.0))
    print("valeurs_au_moins 4 :", valeurs_au_moins(NOTES, SEUIL))
    print("positions_de 3.0 :", positions_de(NOTES, 3.0))
    print("tous_au_moins 4 :", tous_au_moins(NOTES, SEUIL))
    print("sans_doublons :", sans_doublons(NOTES))
    print("liste_inversee :", liste_inversee(NOTES))

    print("\n--- 3. Listes parallèles ---")
    print("nom_du_meilleur :", nom_du_meilleur(NOMS, NOTES))
    print("noms_au_moins 4 :", noms_au_moins(NOMS, NOTES, SEUIL))
    afficher_paires(NOMS, NOTES)

    print("\n--- 4. Tableaux 2D ---")
    print("colonne 1 :", colonne(TABLEAU, 1))
    print("total_ligne 0 :", total_ligne(TABLEAU, 0), "| total_colonne 3 :", total_colonne(TABLEAU, 3))
    print("total_tableau :", total_tableau(TABLEAU))
    print("totaux_lignes :", totaux_lignes(TABLEAU))
    print("moyennes_colonnes :", moyennes_colonnes(TABLEAU))
    print("ligne_du_plus_grand_total :", ligne_du_plus_grand_total(TABLEAU))
    print("nb_dans_ligne_au_dessus (ligne 1, > 4) :", nb_dans_ligne_au_dessus(TABLEAU, 1, SEUIL))
    print("premiere_colonne_au_dessus (ligne 2, > 4) :", premiere_colonne_au_dessus(TABLEAU, 2, SEUIL))
    print("moyenne_colonne_si :", moyenne_colonne_si(TAB_MINUTES, TAB_MINUTES, 1, KO))
    afficher_tableau(creer_table(4, 5))

    print("\n--- 5. Dictionnaires ---")
    print(f"DICO = {DICO}")
    afficher_valeur(DICO, "Ana")
    afficher_valeur(DICO, "Zoé")
    print("somme_valeurs :", somme_valeurs(DICO))
    print("cle_plus_grande_valeur :", cle_plus_grande_valeur(DICO), "| cle_plus_petite_valeur :", cle_plus_petite_valeur(DICO))
    print("nb_valeurs_egales 5 :", nb_valeurs_egales(DICO, 5))
    print("compte_par_valeur :", compte_par_valeur(DICO))
    print("cumul_par_groupe :", cumul_par_groupe(LST_MORCEAUX, TAB_MINUTES, DCT_MORCEAU_ARTISTE))
    print("cle_de_valeur 1 :", cle_de_valeur(DCT_CIRCUIT_VERS_COL, 1))
    print("cles_avec_valeur 5 :", cles_avec_valeur(DICO, 5))
    print("valeur_existe 4 :", valeur_existe(DICO, 4))
    print("dico_depuis_listes :", dico_depuis_listes(NOMS, NOTES))
    print("resultat_plus_grand :", resultat_plus_grand(DICO))
    print("taille_par_cle :", taille_par_cle({"ALP": ["Ana", "Ben"], "MODE": ["Dan"]}))

    print("\n--- 6. Chaînes ---")
    print("nb_caractere :", nb_caractere("abracadabra", "a"))
    print("nb_majuscules :", nb_majuscules("Hello World"))
    print("est_dans :", est_dans("e", "aeiouy"))
    print("texte_inverse :", texte_inverse("python"))
    print("texte_remplace :", texte_remplace("banane", "a", "o"))
    print("sans_espaces :", sans_espaces("bon jour à tous"))
    print("est_palindrome :", est_palindrome("radar"), est_palindrome("python"))

    print("\n--- 7. Slicing ---")
    print("debut 2 :", debut("python", 2), debut([10, 20, 30], 2))
    print("fin 3 :", fin("python", 3), fin([10, 20, 30, 40], 3))
    print("sauf_premier :", sauf_premier("python"))
    print("premiere_moitie :", premiere_moitie("sandbox"))
    print("ajoute_au_milieu :", ajoute_au_milieu("abcd", "XY"), ajoute_au_milieu("abcde", "XY"))
    print("morceau_de_ligne :", morceau_de_ligne(TABLEAU, 0, 1, 3))

    print("\n--- 8. Saisie et affichage ---")
    print("texte_resultat :", texte_resultat(0), texte_resultat(1), texte_resultat(95))
    print("statut :", statut(7000), "/", statut(5000), "/", statut(2500), "/", statut(100))
    afficher_dico(compte_par_valeur(DICO))

# Appel de la procédure main()
if __name__ == "__main__":
    main()
Affichage de Boite_algo.py en cours...