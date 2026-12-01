CREATE TABLE analytics_events (
    event_date Date,
    tenant_id UInt32,
    event_type LowCardinality(String),
    payload String
) ENGINE = MergeTree()
PARTITION BY toYYYYMM(event_date)
ORDER BY (tenant_id, event_date);