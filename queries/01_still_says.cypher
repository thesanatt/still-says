// Documents that have not caught up with the law above them (reviewed cases only).
MATCH (j:Jurisdiction)-[:HAS_RULE]->(low:Rule)-[d:RESTATES {basis: 'reviewed', agrees: false}]->(high:Rule),
      (low)-[:QUOTES]->(ls:Source)-[:HAS_AUTHORITY]->(la:Authority),
      (high)-[:QUOTES]->(hs:Source)-[:HAS_AUTHORITY]->(ha:Authority),
      p = (ha)-[:CONTROLS*1..3]->(la)
RETURN j.code AS state, d.field AS about, la.name AS document_layer, d.low AS document_says,
       ha.name AS law_layer, d.high AS law_says, length(p) AS layers_apart,
       low.name AS doc_rule, ls.title AS document, ls.url AS url, substring(ls.sha256, 0, 12) AS doc_sha,
       high.name AS law_rule, high.pinpoint AS cite, substring(hs.sha256, 0, 12) AS law_sha
ORDER BY state, layers_apart DESC;
