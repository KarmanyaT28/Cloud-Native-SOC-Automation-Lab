CREATE TABLE IF NOT EXISTS ioc_enrichment_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ioc_value TEXT NOT NULL,
    ioc_type TEXT NOT NULL,
    source TEXT,
    risk_score INTEGER,
    severity TEXT,
    enrichment_status TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
