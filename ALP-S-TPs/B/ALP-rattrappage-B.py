# Imports
from RattrapageHelper import *
# Constantes

# Procédures et fonctions
def entree():
    etudiant = str(input("Saisir étudiant(e) : "))
    cours = str(input("Saisir cours : "))
    
    return etudiant,cours

def verifier_rattrapage(etudiantCherche,coursCherche):
    index_etudiant, indexCours = -1, -1

    for i in range(len(etudiantes)):
        if etudiantes[i] == etudiantCherche:
            index_etudiant = i

    for j in range(len(cours)):
        if cours[j] == coursCherche:
            index_cours = j

    affichage(etudiantCherche, coursCherche, index_etudiant, index_cours)


    
def affichage(etudiantCherche, coursCherche, index_etudiant, index_cours):
    print()
    if index_etudiant == -1:
        print(f"Il n'y a pas d'étudiant {etudiantCherche} à l'ESIG.")
    if index_cours == -1:
        print(f"Il n'y a pas de cours {coursCherche} à l'ESIG.")

    if index_etudiant != -1 and index_cours != -1:
        if tab_rattrapages[index_etudiant][index_cours] == True:
            print(f"{etudiantCherche} doit faire le rattrapage {coursCherche}.")
        else:
            print(f"{etudiantCherche} n'a pas besoin de faire le rattrapage {coursCherche}.")


# Procédure main()
def main():
    etudiantCherche,coursCherche = entree()
    
    #isEsigStudent(etudiant)
    trouveEtudiant,trouveCours = False , False 
    for i in range(len(etudiantes)):
        etudiant = etudiantes[i]
        ligne = tab_rattrapages[i]
        
        #print(f"student : {etudiant} => {ligne}")
        if etudiant == etudiantCherche:
            trouveEtudiant = True 
            for colonne in range(len(ligne)):
                if ligne[colonne] == True and cours[colonne] == coursCherche:
                    trouveCours = True 
                    print(f"{etudiant} doit faire le rattrapage {cours[colonne]}")
 
    if trouveEtudiant == False :
        print(f"Il n'y a pas d'étudiant {etudiantCherche} à l'ESIG.")
    if trouveCours == False :
        print(f"Il n'y a pas de cours {coursCherche} à l'ESIG.")
    
# Appel de la procédure main()
if __name__ == "__main__":
    main()
