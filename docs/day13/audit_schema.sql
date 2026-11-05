CREATE TABLE payroll_audit_log (
    event_id BIGINT PRIMARY KEY,
    event_timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    actor_id VARCHAR(100) NOT NULL,
    action VARCHAR(100) NOT NULL,
    target_type VARCHAR(50) NOT NULL,
    target_id VARCHAR(100) NOT NULL,
    source_ip VARCHAR(45),
    request_id VARCHAR(100),
    outcome VARCHAR(20) NOT NULL,
    before_state JSON,
    after_state JSON,
    previous_hash CHAR(64) NOT NULL,
    entry_hash CHAR(64) NOT NULL UNIQUE
);