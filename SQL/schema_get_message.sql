SELECT
    u.nickname AS sender,
    m.msg,
    m.timestamp
FROM messages m
JOIN users u ON u.id = m.from_user
WHERE m.to_user = ?
ORDER BY m.timestamp;
