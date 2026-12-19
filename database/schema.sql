CREATE DATABASE IF NOT EXISTS agentic_ai_db;

USE agentic_ai_db;

CREATE TABLE IF NOT EXISTS agent_history (
    id INT NOT NULL AUTO_INCREMENT,
    user_request TEXT NOT NULL,
    task_result TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
