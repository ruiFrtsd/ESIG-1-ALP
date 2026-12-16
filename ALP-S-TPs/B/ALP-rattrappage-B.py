# Imports
from RattrapageHelper import *
# Constantes

# Procédures et fonctions
def entree():
    etudiant = str(input("Saisir étudiant(e) : "))
    cours = str(input("Saisir cours : "))
    
    return etudiant,cours




    
def affichage(dnf,etudiant,cours):
    if dnf :
        print(f"Il n'y a pas d'étudiant {etudiant} à l'ESIG.")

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
