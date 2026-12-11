// A rule changed. Walk down the RESTATES chain: which documents restate it, at which layer, how many hops away?
MATCH p = (low:Rule)-[:RESTATES*1..3]->(top:Rule {name: $rule})
MATCH (low)-[:QUOTES]->(doc:Source)-[:HAS_AUTHORITY]->(a:Authority)
RETURN a.name AS layer, doc.name AS source, doc.title AS document, doc.url AS url,
       substring(doc.sha256, 0, 12) AS sha, collect(DISTINCT low.name) AS passages,
       min(length(p)) AS hops_from_changed_rule,
       any(x IN collect(head(relationships(p)).agrees) WHERE x = false) AS disagrees
ORDER BY hops_from_changed_rule, layer;
