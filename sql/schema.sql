CREATE DATABASE IF NOT EXISTS db_machine_voting;
USE db_machine_voting;

CREATE TABLE IF NOT EXISTS candidates (
    id INT NOT NULL AUTO_INCREMENT,
    vote_number INT NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE IF NOT EXISTS votes (
    id INT NOT NULL AUTO_INCREMENT,
    candidate_id INT DEFAULT NULL,
    date_hour DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    FOREIGN KEY (candidate_id) REFERENCES candidates(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO candidates (vote_number, name) VALUES
    (1234, 'Jampaguara'),
    (4567, 'Shaulin'),
    (8989, 'Kendry')
ON DUPLICATE KEY UPDATE name = VALUES(name);
