# Imports

# Constantes
NOTES = [
    [2,5,3,6],
    [4,1,4,4],
    [4,4,2,4],
    [4,4,2,4],
    [4,4,2,4],
    [3,4,5,6]
]

# Procédures et fonctions
moy_generale_eleve = []
moy_generale_eval = []

def show_moy_eleve():
    for ligne in range(len(NOTES)):
        moy = 0
        for colonne in range(len(NOTES[ligne])):
            moy += NOTES[ligne][colonne]
        moy = moy / len(NOTES[ligne])
        moy_generale_eleve.append(moy)
    print(moy_generale_eleve)


def show_moy_eval():
    nb_colonne = len(NOTES[0])
    for colonne in range(nb_colonne):
        moy = 0
        for ligne in range(len(NOTES)):
            moy += NOTES[ligne][colonne]
        moy = moy / len(NOTES)
        moy_generale_eval.append(round(moy,00))
    print(moy_generale_eval)


# Procédure main()
def main():
    show_moy_eleve()
    show_moy_eval()
    
# Appel de la procédure main()
if __name__ == "__main__":
    main()
