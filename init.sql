-- Pritam AI Database Schema
-- SQLite Database Initialization

-- Conversation History
CREATE TABLE IF NOT EXISTS conversations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_message TEXT NOT NULL,
    ai_response TEXT NOT NULL,
    language VARCHAR(5) DEFAULT 'hi',
    conversation_id TEXT,
    metadata JSON
);

CREATE INDEX idx_conversations_timestamp ON conversations(timestamp);
CREATE INDEX idx_conversations_conversation_id ON conversations(conversation_id);

-- Command History
CREATE TABLE IF NOT EXISTS command_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    command TEXT NOT NULL,
    action TEXT NOT NULL,
    params JSON,
    success BOOLEAN DEFAULT 1,
    error_message TEXT,
    execution_time_ms INTEGER
);

CREATE INDEX idx_command_history_timestamp ON command_history(timestamp);
CREATE INDEX idx_command_history_action ON command_history(action);

-- User Preferences
CREATE TABLE IF NOT EXISTS preferences (
    key VARCHAR(50) PRIMARY KEY,
    value TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Default preferences
INSERT OR IGNORE INTO preferences (key, value) VALUES
    ('language', 'hi'),
    ('voice_enabled', 'true'),
    ('wake_word', 'hey pritam'),
    ('auto_start', 'true'),
    ('voice_name', 'hi-IN-SwaraNeural'),
    ('ai_provider', 'gemini'),
    ('ai_model', 'gemini-pro');

-- Voice Patterns (Learning)
CREATE TABLE IF NOT EXISTS voice_patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    phrase TEXT NOT NULL,
    intent TEXT NOT NULL,
    confidence REAL DEFAULT 0.0,
    success_count INTEGER DEFAULT 0,
    failure_count INTEGER DEFAULT 0,
    last_used DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_voice_patterns_phrase ON voice_patterns(phrase);
CREATE INDEX idx_voice_patterns_intent ON voice_patterns(intent);

-- Automation Scripts
CREATE TABLE IF NOT EXISTS automation_scripts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    script_type VARCHAR(20), -- 'desktop', 'browser', 'custom'
    script_content TEXT NOT NULL,
    is_active BOOLEAN DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Files Accessed
CREATE TABLE IF NOT EXISTS files_accessed (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filepath TEXT NOT NULL,
    action VARCHAR(20), -- 'read', 'write', 'delete'
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_files_accessed_filepath ON files_accessed(filepath);
CREATE INDEX idx_files_accessed_timestamp ON files_accessed(timestamp);

-- Activity Log
CREATE TABLE IF NOT EXISTS activity_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    activity_type VARCHAR(50) NOT NULL,
    details TEXT,
    metadata JSON
);

CREATE INDEX idx_activity_log_timestamp ON activity_log(timestamp);
CREATE INDEX idx_activity_log_type ON activity_log(activity_type);

-- User Feedback
CREATE TABLE IF NOT EXISTS user_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    command_id INTEGER,
    rating INTEGER CHECK(rating >= 1 AND rating <= 5),
    feedback_text TEXT,
    FOREIGN KEY (command_id) REFERENCES command_history(id)
);

-- Create views for analytics

-- Recent activity view
CREATE VIEW IF NOT EXISTS recent_activity AS
SELECT
    timestamp,
    activity_type,
    details
FROM activity_log
ORDER BY timestamp DESC
LIMIT 100;

-- Command success rate
CREATE VIEW IF NOT EXISTS command_success_rate AS
SELECT
    action,
    COUNT(*) as total_executions,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful,
    ROUND(100.0 * SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as success_rate
FROM command_history
GROUP BY action;

-- Most used commands
CREATE VIEW IF NOT EXISTS popular_commands AS
SELECT
    command,
    COUNT(*) as usage_count,
    AVG(execution_time_ms) as avg_execution_time
FROM command_history
WHERE success = 1
GROUP BY command
ORDER BY usage_count DESC
LIMIT 20;
