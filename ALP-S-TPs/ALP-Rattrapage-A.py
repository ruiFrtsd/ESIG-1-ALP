# Imports
from RattrapageHelper import *

# Constantes

# Procédures et fonctions
def checkCoursDuree(cours_choisi): #A.1
    trouver = False 
    for element_dans_liste in dicoDurées:
        if element_dans_liste == cours_choisi:
            trouver = True 
            print(f"L'évalutation de rattrapage pour {element_dans_liste} à une durée de {dicoDurées[element_dans_liste]}min")
    if trouver == False:
        print("Cours introuvable")
        
def listerCoursDuree(): #A.2
    for element_dans_liste in dicoDurées:
        print(f"Le rattrapage pour {element_dans_liste} à une durée de {dicoDurées[element_dans_liste]}min")
        
def plusLongueDuree():#A.3
    lePlusLong,idDuPlusLong = 0,-1
    for element in dicoDurées:
        if dicoDurées[element] > lePlusLong:
            lePlusLong = dicoDurées[element]
            idDuPlusLong = element
    print(f"Le rattrapage pour {idDuPlusLong} est le plus long avec un total de {lePlusLong}minutes")
    
def totalTempsCoursDuree():#A.4
    totalTime=0
    for element in dicoDurées:
        totalTime += dicoDurées[element]
    print(totalTime)

def compteDuree(aCompter):#A.5
    cpt = 0
    for element in dicoDurées:
        if dicoDurées[element] == aCompter:
            cpt +=1
    print(cpt)

def entree():
    return  input("Quel cours souhaitez vous en savoir la durée ? ")


# Procédure main()
def main():
    cours_choisi = entree()
    
    checkCoursDuree(cours_choisi)
    print("x-x-x-x-x-x-x-x-x")
    listerCoursDuree()
    print("x-x-x-x-x-x-x-x-x")
    plusLongueDuree()
    print("x-x-x-x-x-x-x-x-x")
    totalTempsCoursDuree()
    print("x-x-x-x-x-x-x-x-x")
    aCompter = int(input("quel duree d'éval a compter : "))
    compteDuree(aCompter)
    print("x-x-x-x-x-x-x-x-x")
# Appel de la procédure main()
if __name__ == "__main__":
    main()