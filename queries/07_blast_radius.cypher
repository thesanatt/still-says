// If this saved source changes, which rules, answers and programs are affected?
// relate -d ./store --read-only --param source=MI-S15 -f queries/03_blast_radius.cypher
MATCH (s:Source {name: $source})<-[:QUOTES]-(r:Rule)<-[:HAS_RULE]-(j:Jurisdiction)
OPTIONAL MATCH (r)-[:COVERS|CAPS|EXCLUDES|ABOUT]->(e:Expense)
OPTIONAL MATCH (r)-[:REQUIRES]->(d:Document)
RETURN j.code AS state, r.name AS rule, r.category AS answer_type, r.engine_use AS used_for,
       collect(DISTINCT e.name) AS expenses, collect(DISTINCT d.name) AS documents
ORDER BY answer_type, rule;
