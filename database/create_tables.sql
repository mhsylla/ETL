-- Architecture de la base de données Football Analytics

CREATE TABLE IF NOT EXISTS continents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS teams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    id_continent INTEGER,
    FOREIGN KEY (id_continent) REFERENCES continents(id)
);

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