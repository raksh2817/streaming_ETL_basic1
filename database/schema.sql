-- Database schema for ETL pipeline
-- This creates tables for storing streaming data

-- Main data table for streaming records
CREATE TABLE IF NOT EXISTS streaming_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    record_id TEXT NOT NULL,
    data_type TEXT NOT NULL,
    value REAL,
    metadata TEXT,
    processed_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Aggregated statistics table
CREATE TABLE IF NOT EXISTS data_statistics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    data_type TEXT NOT NULL,
    total_records INTEGER DEFAULT 0,
    avg_value REAL,
    min_value REAL,
    max_value REAL,
    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(date, data_type)
);

-- Pipeline status table
CREATE TABLE IF NOT EXISTS pipeline_status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    status TEXT NOT NULL,
    records_processed INTEGER DEFAULT 0,
    last_run DATETIME DEFAULT CURRENT_TIMESTAMP,
    error_message TEXT
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_timestamp ON streaming_records(timestamp);
CREATE INDEX IF NOT EXISTS idx_data_type ON streaming_records(data_type);
CREATE INDEX IF NOT EXISTS idx_date_type ON data_statistics(date, data_type);

