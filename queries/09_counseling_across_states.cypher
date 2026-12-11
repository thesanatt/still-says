// Compare one expense across every program: covered, capped (per session or per claim), excluded.
// relate -d ./store --read-only --param expense=counseling -f queries/05_counseling_across_states.cypher
MATCH (j:Jurisdiction)
OPTIONAL MATCH (j)-[:HAS_RULE]->(c:Rule)-[:COVERS]->(:Expense {name: $expense})
OPTIONAL MATCH (j)-[:HAS_RULE]->(k:Rule)-[:CAPS]->(:Expense {name: $expense})
OPTIONAL MATCH (j)-[:HAS_RULE]->(x:Rule)-[:EXCLUDES]->(:Expense {name: $expense})
RETURN j.code AS state, count(DISTINCT c) > 0 AS covered,
       collect(DISTINCT CASE WHEN k.p_amount_cents IS NULL THEN null ELSE toString(k.p_amount_cents / 100) + ' per ' + coalesce(k.p_per, '?') END) AS caps,
       count(DISTINCT x) > 0 AS excluded
ORDER BY state;
