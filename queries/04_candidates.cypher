// Unreviewed: typed values differ between a lower and a higher layer. Many are scope differences. Read before citing.
MATCH (j:Jurisdiction)-[:HAS_RULE]->(low:Rule)-[d:RESTATES {basis: 'derived', agrees: false}]->(high:Rule)
RETURN j.code AS state, low.name AS lower_rule, high.name AS higher_rule, d.field AS field, d.low AS lower_value, d.high AS higher_value
ORDER BY state;
