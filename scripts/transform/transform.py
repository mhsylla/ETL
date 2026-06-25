import os
import pandas as pd

def clean_data(df):
    """Sous-étape 1 : Nettoyage des données brutes"""
    print("- Nettoyage des données...")
    
    # 1. Gestion des valeurs manquantes (Seule la colonne market value a des manques : 160/192)
    # On remplace les manques par la valeur médiane du continent pour ne pas fausser l'analyse
    df['squad_total_market_value_eur'] = df.groupby('continent')['squad_total_market_value_eur'].transform(
        lambda x: x.fillna(x.median())
    )
    
    # 2. Vérification des doublons
    doublons = df.duplicated().sum()
    if doublons > 0:
        df = df.drop_duplicates()
        print(f"  -> {doublons} doublons supprimés.")
        
    # 3. Standardisation du texte (Mettre les noms d'équipes en minuscules et sans espaces superflus)
    df['team'] = df['team'].str.strip().str.lower()
    df['continent'] = df['continent'].str.strip().str.lower()
    
    return df

def add_kpis(df):
    """Sous-étape 2 : Création des indicateurs de performance (KPI)"""
    print("- Calcul des indicateurs de performance...")
    
    # Total de matchs joués ces 4 dernières années (Évite la division par zéro avec +1)
    df['total_games_last_4y'] = df['wins_last_4y'] + df['draws_last_4y'] + df['losses_last_4y']
    
    # KPI 1 : Efficacité offensive (Buts marqués par match)
    df['avg_goals_scored_per_match'] = round(df['goals_scored_last_4y'] / (df['total_games_last_4y'] + 1), 2)
    
    # KPI 2 : Solidité défensive (Buts encaissés par match)
    df['avg_goals_received_per_match'] = round(df['goals_received_last_4y'] / (df['total_games_last_4y'] + 1), 2)

    # KPI 3 : Score d'expérience cumulée
    df['historical_experience_score'] = df['world_cup_participations_before'] + (df['world_cup_titles_before'] * 5)
    
    return df

def transform_pipeline():
    chemin_input = "data/raw/team_performances.csv"
    chemin_output = "data/processed/teams_kpi.csv"
    
    if not os.path.exists(chemin_input):
        raise FileNotFoundError(f"Fichier brut introuvable : {chemin_input}")
        
    # Extraction locale
    df_raw = pd.read_csv(chemin_input)
    print("Début du pipeline de Transformation...")
    
    # Application des étapes
    df_cleaned = clean_data(df_raw)
    df_enriched = add_kpis(df_cleaned)
    
    # Sélection des colonnes utiles pour ton rapport final
    colonnes_finales = [
        'version', 'team', 'continent', 'is_host', 'squad_total_market_value_eur', 
        'fifa_rank_pre_tournament', 'avg_goals_scored_per_match', 'avg_goals_received_per_match',
        'historical_experience_score', 'winner', 'finalist', 'semi_finalist', 'quarter_finalist'
    ]
    df_final = df_enriched[colonnes_finales]
    
    # Sauvegarde
    os.makedirs(os.path.dirname(chemin_output), exist_ok=True)
    df_final.to_csv(chemin_output, index=False)
    print(f"[OK] Fichier nettoyé et enrichi sauvegardé dans : {chemin_output}")

if __name__ == "__main__":
    transform_pipeline()