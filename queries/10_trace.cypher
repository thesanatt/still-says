// Full provenance for one rule: program -> rule -> quote -> saved source (url, retrieval time, sha256).
// relate -d ./store --read-only --param rule=MI-REPORT-1 -f queries/06_trace.cypher
MATCH p = (j:Jurisdiction)-[:HAS_RULE]->(r:Rule {name: $rule})-[:QUOTES]->(s:Source)
RETURN j.name AS program, r.name AS rule, r.summary AS plain_language, r.text AS verbatim_quote,
       r.pinpoint AS pinpoint, s.url AS source_url, s.retrieved_at AS retrieved_at, s.sha256 AS sha256,
       r.fragment_url AS jump_to_quote;
