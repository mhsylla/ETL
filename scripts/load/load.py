import os
import sqlite3
import pandas as pd

def load_to_database():
    # Modification des chemins pour pointer vers le dossier de la racine
    chemin_input = "data/processed/teams_kpi.csv"
    chemin_db = "database/football_analytics.db"
    
    if not os.path.exists(chemin_input):
        raise FileNotFoundError(f"Fichier transformé introuvable : {chemin_input}")
        
    print("Étape 3 : Chargement et création de la base de données relationnelle à la racine...")
    df = pd.read_csv(chemin_input)
    
    # Création automatique du dossier database/ à la racine s'il n'existe pas
    os.makedirs(os.path.dirname(chemin_db), exist_ok=True)
    
    # Connexion à SQLite (Active le support des clés étrangères)
    conn = sqlite3.connect(chemin_db)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    # --- TÂCHE 1 & 2 : CRÉATION DES TABLES ET RELATIONS ---
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS continents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        id_continent INTEGER,
        FOREIGN KEY (id_continent) REFERENCES continents(id)
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS team_performances (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_team INTEGER,
        version INTEGER NOT NULL,
        is_host INTEGER NOT NULL,
        market_value_eur REAL,
        fifa_rank INTEGER,
        avg_goals_scored REAL,
        avg_goals_received REAL,
        historical_experience_score INTEGER,
        winner INTEGER,
        finalist INTEGER,
        semi_finalist INTEGER,
        quarter_finalist INTEGER,
        FOREIGN KEY (id_team) REFERENCES teams(id)
    );
    """)
    
    # --- TÂCHE 3 : CHARGEMENT DES DONNÉES ---
    # Insertion des continents uniques
    continents_uniques = df['continent'].unique()
    for cont in continents_uniques:
        cursor.execute("INSERT OR IGNORE INTO continents (name) VALUES (?)", (cont,))
        
    # Insertion des équipes uniques
    teams_uniques = df[['team', 'continent']].drop_duplicates()
    for _, row in teams_uniques.iterrows():
        cursor.execute("SELECT id FROM continents WHERE name = ?", (row['continent'],))
        id_cont = cursor.fetchone()[0]
        cursor.execute("INSERT OR IGNORE INTO teams (name, id_continent) VALUES (?, ?)", (row['team'], id_cont))
        
    # Nettoyage préventif des anciennes performances pour éviter les doublons cumulés lors des tests
    cursor.execute("DELETE FROM team_performances;")
    
    # Insertion des performances
    for _, row in df.iterrows():
        cursor.execute("SELECT id FROM teams WHERE name = ?", (row['team'],))
        id_team = cursor.fetchone()[0]
        
        cursor.execute("""
        INSERT INTO team_performances (
            id_team, version, is_host, market_value_eur, fifa_rank, 
            avg_goals_scored, avg_goals_received, historical_experience_score,
            winner, finalist, semi_finalist, quarter_finalist
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            id_team, row['version'], row['is_host'], row['squad_total_market_value_eur'], row['fifa_rank_pre_tournament'],
            row['avg_goals_scored_per_match'], row['avg_goals_received_per_match'], row['historical_experience_score'],
            row['winner'], row['finalist'], row['semi_finalist'], row['quarter_finalist']
        ))
        
    conn.commit()
    print("[OK] Données dispatchées dans les tables relationnelles.")
    
    # --- TÂCHE 4 : VÉRIFICATION DE L'INTÉGRITÉ ET COHÉRENCE ---
    print("- Vérification de la cohérence des données...")
    
    # Vérification 1 : Nombre de lignes total transféré
    cursor.execute("SELECT COUNT(*) FROM team_performances")
    nb_perf = cursor.fetchone()[0]
    
    # Vérification 2 : Orphelins (clés étrangères invalides)
    cursor.execute("SELECT COUNT(*) FROM team_performances WHERE id_team NOT IN (SELECT id FROM teams)")
    orphelins = cursor.fetchone()[0]
    
    if nb_perf == len(df) and orphelins == 0:
        print(f"  -> Validation réussie : {nb_perf}/{len(df)} lignes chargées avec 0 erreur d'intégrité.")
    else:
        print(f"  -> Attention : {orphelins} erreurs de clés étrangères détectées ou écart de lignes.")
        
    conn.close()

if __name__ == "__main__":
    load_to_database()