// One program, one expense: deadline, police-report rule, coverage and caps, documents, where to send it.
// relate -d ./store --read-only --param state=MI --param expense=counseling -f queries/02_file_here.cypher
MATCH (j:Jurisdiction {code: $state})-[:HAS_RULE]->(r:Rule)-[:QUOTES]->(s:Source)
WHERE r.category IN ['filing_deadline', 'reporting_requirement', 'residency', 'submission']
   OR (r.category IN ['covered_expense', 'expense_cap', 'excluded_expense'] AND EXISTS { (r)-->(:Expense {name: $expense}) })
   OR (r.category = 'required_document' AND (r.expense IS NULL OR r.expense = $expense))
RETURN r.category AS step, r.name AS rule, r.summary AS says, r.pinpoint AS cite, s.name AS source,
       substring(s.sha256, 0, 12) AS sha256
ORDER BY step, rule;
