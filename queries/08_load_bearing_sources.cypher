// The sources that carry the most decision rules, and whether each is the state's own text or a republished copy.
MATCH (s:Source)<-[:QUOTES]-(r:Rule {engine_use: 'decision'})
WITH s, count(r) AS decisions
MATCH (s)-[:PUBLISHED_FOR]->(j:Jurisdiction)
RETURN j.code AS state, s.name AS source, s.kind AS kind, s.host AS host, s.republisher AS republished_copy,
       decisions, substring(s.sha256, 0, 12) AS sha256
ORDER BY decisions DESC LIMIT 15;
