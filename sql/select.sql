USE db_machine_voting;

SELECT
    c.name AS candidate,
    c.vote_number,
    COUNT(v.id) AS total_votes
FROM candidates c
LEFT JOIN votes v ON v.candidate_id = c.id
GROUP BY c.id, c.name, c.vote_number
ORDER BY total_votes DESC;

-- 2. Total null (blank) votes
SELECT COUNT(*) AS null_votes
FROM votes
WHERE candidate_id IS NULL;

SELECT COUNT(*) AS total_votes_cast
FROM votes;

SELECT
    c.name AS candidate,
    COUNT(v.id) AS total_votes
FROM candidates c
JOIN votes v ON v.candidate_id = c.id
GROUP BY c.id, c.name
ORDER BY total_votes DESC
LIMIT 1;

SELECT
    c.name AS candidate,
    COUNT(v.id) AS total_votes,
    ROUND(
        COUNT(v.id) * 100.0 / (SELECT COUNT(*) FROM votes WHERE candidate_id IS NOT NULL),
        2
    ) AS vote_percentage
FROM candidates c
JOIN votes v ON v.candidate_id = c.id
GROUP BY c.id, c.name
ORDER BY vote_percentage DESC;

SELECT
    DATE_FORMAT(date_hour, '%Y-%m-%d %H:00') AS vote_hour,
    COUNT(*) AS votes_in_period
FROM votes
GROUP BY vote_hour
ORDER BY vote_hour;

SELECT
    v.id,
    COALESCE(c.name, 'Null vote') AS candidate,
    v.date_hour
FROM votes v
LEFT JOIN candidates c ON c.id = v.candidate_id
ORDER BY v.date_hour DESC;