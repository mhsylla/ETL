Sujet: Analyse des facteurs de succès à la Coupe du Monde : l'impact de la fraîcheur physique, de la valeur marchande et de l'historique des sélections.

Données a extraire: 
- L'historique de tous les matchs des dernières Coupes du Monde (scores, tirs, possession, cartons, kilomètres parcourus si dispos).
- Récupérer les statistiques individuelles de chaque joueur sélectionné (âge, sélections internationales, buts marqués, club d'origine).
- Extraire la valeur marchande de chaque effectif et de chaque joueur au moment de la compétition.
- La **fraîcheur physique** (ou l'indice de fatigue). Estimation de la fatigue d'un joueur en calculant son temps de jeu accumulé en club juste avant la Coupe du Monde.

### 1. Le Plan de Transformation (`scripts/transform.py`)

Voici les 3 nouveaux axes informatiques que tu peux développer avec ces colonnes :

- **Axe 1 : L'efficacité offensive pré-tournoi**
    
    - **Logique :** Calculer le ratio de buts marqués par rapport aux victoires/matchs joués sur les 4 dernières années.
        
    - **Colonnes utilisées :** `goals_scored_last_4y`, `wins_last_4y`, `draws_last_4y`, `losses_last_4y`.
        
- **Axe 2 : L'impact financier sur la performance (Le ROI du foot)**
    
    - **Logique :** Est-ce que la valeur marchande d'une équipe garantit d'atteindre le dernier carré (`winner`, `finalist`, `semi_finalist`) ?
        
    - **Colonnes utilisées :** `squad_total_market_value_eur`, `winner`, `finalist`, `semi_finalist`.
        
- **Axe 3 : Le poids de l'expérience historique**
    
    - **Logique :** Est-ce que le nombre de participations passées ou de quarts de finale atteints dans l'histoire aide à passer les poules de l'édition actuelle ?
        
    - **Colonnes utilisées :** `world_cup_participations_before`, `quarterfinals_before`, `quarter_finalist`.