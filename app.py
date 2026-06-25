import streamlit as pd
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# Configuration de la page
st.set_page_config(page_title="World Cup Analytics", layout="wide")
st.title("🏆 Analyse des Performances de la Coupe du Monde")
st.markdown("Cette application visualise les données chargées et nettoyées via notre pipeline ETL.")

# Connexion à la base de données
def load_data():
    conn = sqlite3.connect("database/football_analytics.db")
    query = """
    SELECT 
        t.name as team, 
        c.name as continent, 
        p.version, 
        p.market_value_eur, 
        p.fifa_rank, 
        p.avg_goals_scored, 
        p.avg_goals_received, 
        p.historical_experience_score,
        p.winner, 
        p.finalist, 
        p.semi_finalist
    FROM team_performances p
    JOIN teams t ON p.id_team = t.id
    JOIN continents c ON t.id_continent = c.id
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

try:
    df = load_data()
    
    # --- BARRE LATÉRALE (FILTRES) ---
    st.sidebar.header("Filtres")
    continents = st.sidebar.multiselect("Choisir un continent", options=df['continent'].unique(), default=df['continent'].unique())
    df_filtered = df[df['continent'].isin(continents)]

    # --- KPI TOP CARDS ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Nombre d'équipes uniques", df_filtered['team'].nunique())
    col2.metric("Moyenne Valeur Marchande", f"{round(df_filtered['market_value_eur'].mean() / 1e6, 1)} M€")
    col3.metric("Buts max marqués (Moy.)", f"{df_filtered['avg_goals_scored'].max()} / match")

    st.markdown("---")

    # --- AXE 1 : EFFICACITÉ OFFENSIVE ---
    st.subheader("⚽ Efficacité Offensive vs Solidité Défensive")
    fig_eff = px.scatter(
        df_filtered, 
        x="avg_goals_scored", 
        y="avg_goals_received", 
        color="continent",
        hover_name="team",
        labels={"avg_goals_scored": "Buts marqués par match (Moy. 4 ans)", "avg_goals_received": "Buts encaissés par match (Moy. 4 ans)"},
        title="Positionnement offensif et défensif des équipes"
    )
    st.plotly_chart(fig_eff, use_container_width=True)

    # --- AXE 2 : IMPACT FINANCIER ET PERFORMANCE ---
    st.subheader("💰 Impact Financier sur la Performance")
    
    # Création d'une colonne statut pour le graphique
    df_filtered['Statut'] = 'Éliminé avant le dernier carré'
    df_filtered.loc[df_filtered['semi_finalist'] == 1, 'Statut'] = 'Demi-finaliste'
    df_filtered.loc[df_filtered['finalist'] == 1, 'Statut'] = 'Finaliste'
    df_filtered.loc[df_filtered['winner'] == 1, 'Statut'] = 'Vainqueur'

    fig_box = px.box(
        df_filtered, 
        x="Statut", 
        y="market_value_eur", 
        color="Statut",
        title="Distribution de la valeur marchande selon le résultat final",
        labels={"market_value_eur": "Valeur marchande (en EUR)"}
    )
    st.plotly_chart(fig_box, use_container_width=True)

    # --- AXE 3 : EXPÉRIENCE HISTORIQUE ---
    st.subheader("📈 Expérience Historique vs Classement FIFA")
    fig_exp = px.scatter(
        df_filtered,
        x="fifa_rank",
        y="historical_experience_score",
        size="market_value_eur",
        color="continent",
        hover_name="team",
        title="Lien entre le Rang FIFA et le Score d'expérience (Taille = Valeur Marchande)"
    )
    st.plotly_chart(fig_exp, use_container_width=True)

except Exception as e:
    st.error(f"Erreur lors du chargement de la base de données : {e}")
    st.warning("Assure-toi d'avoir exécuté ton pipeline ETL (`main.py`) pour générer la base de données avant de lancer l'application.")