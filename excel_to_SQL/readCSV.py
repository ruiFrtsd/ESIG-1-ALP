import os
import pandas as pd

import tkinter
from tkinter import filedialog

# Optionnel : afficher toutes les colonnes sans qu'elles soient coupées par "..."
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)


def lire_et_afficher_pandas(chemin_fichier):
    if not os.path.exists(chemin_fichier):
        print(f"Erreur : Le fichier '{chemin_fichier}' est introuvable.")
        return

    extension = os.path.splitext(chemin_fichier)[1].lower()

    try:
        if extension == '.csv':
            # sep=None et engine='python' détectent automatiquement le séparateur (, ou ;)
            df = pd.read_csv(chemin_fichier, sep=None, engine='python')

        elif extension == '.json':
            df = pd.read_json(chemin_fichier)

        else:
            print(
                f"Format non supporté ({extension}). Utilisez un fichier .csv ou"
                " .json."
            )
            return

        print(f"--- Aperçu de : {chemin_fichier} ---")
        print(df.to_string())  # Affiche le tableau (les 5 premières et 5 dernières lignes si très grand)

        # Pour afficher absolument toutes les lignes d'un grand fichier :
        # print(df.to_string())

    except Exception as e:
        print(f"Une erreur est survenue lors de la lecture : {e}")


# --- Exemples d'utilisation ---
if __name__ == '__main__':
    print((filedialog.askopenfilename()))
    lire_et_afficher_pandas(str(filedialog.askopenfilename()))
