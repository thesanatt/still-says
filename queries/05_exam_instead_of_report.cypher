// Where does a forensic exam count instead of a police report? Every answer keeps its quote and source fingerprint.
MATCH (j:Jurisdiction)-[:HAS_RULE]->(r:Rule)-[:ACCEPTS_INSTEAD]->(:ReportAlternative {name: 'forensic_exam'}),
      (r)-[:QUOTES]->(s:Source)
RETURN j.code AS state, r.name AS rule, r.summary AS says, s.name AS source, substring(s.sha256, 0, 12) AS sha256
ORDER BY state, rule;
