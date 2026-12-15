# Imports
from RattrapageHelper import *
# Constantes

# Procédures et fonctions
def entree():
    etudiant = str(input("Saisir étudiant(e) : "))
    cours = str(input("Saisir cours : "))
    
    return etudiant,cours

def isEsigStudent(etudiant):
    trouve = False
    for eleve in etudiantes:
        if eleve == etudiant:
            trouve = True
    if trouve == True :
        return etudiant
    else :
        affichage(True,etudiant,None)

def affichage(dnf,etudiant,cours):
    if dnf :
        print(f"Il n'y a pas d'étudiant {etudiant} à l'ESIG.")

# Procédure main()
def main():
    etudiant,cours = entree()
    
    isEsigStudent(etudiant)
    
# Appel de la procédure main()
if __name__ == "__main__":
    main()
