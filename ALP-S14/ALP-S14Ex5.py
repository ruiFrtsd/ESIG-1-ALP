# Imports

# Constantes

# Procédures et fonctions


def creation_du_tableau(xy):
    table_de_pythagore = []
    for ligne in range(1,xy+1):
        new_ligne = []
        for colonne in range(1,xy+1):
            new_ligne.append(colonne*ligne)
        table_de_pythagore.append(new_ligne)
    
    for i in range(len(table_de_pythagore)):
        print(table_de_pythagore[i])
    
def creation_du_tableau_xy(nb_ligne,nb_col):
    table_de_pythagore = []
    for ligne in range(1,nb_ligne+1):
        new_ligne = []
        for colonne in range(1,nb_col+1):
            new_ligne.append(colonne*ligne)
        table_de_pythagore.append(new_ligne)
    
    for i in range(len(table_de_pythagore)):
        print(table_de_pythagore[i])  
    

# Procédure main()
def main():
    creation_du_tableau(12)
    print("*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")
    creation_du_tableau_xy(10,12)
    
# Appel de la procédure main()
if __name__ == "__main__":
    main()
