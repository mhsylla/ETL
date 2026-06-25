import os
import pandas as pd

def extract_raw_data():
    """
    Étape EXTRACT : Charge le fichier brut téléchargé depuis Kaggle
    """
    chemin_brut = "data/raw/team_performances.csv"
    
    # 1. Vérification de sécurité : le fichier existe-t-il ?
    if not os.path.exists(chemin_brut):
        raise FileNotFoundError(
            f"\n[Erreur] Le fichier {chemin_brut} est introuvable.\n"
        )
    
    print("Étape 1 : Extraction des données brutes en cours...")
    
    # 2. Lecture du fichier CSV
    df = pd.read_csv(chemin_brut)
    
    # 3. Message de succès avec les dimensions du fichier
    print(f"[OK] Extraction réussie ! {df.shape[0]} lignes et {df.shape[1]} colonnes ont été chargées.")
    
    return df

if __name__ == "__main__":
    # Test local du script d'extraction
    try:
        df_equipes = extract_raw_data()
    except Exception as e:
        print(e)