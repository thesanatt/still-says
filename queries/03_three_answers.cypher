// Chains of three layers where at least one link disagrees.
MATCH p = (bottom:Rule)-[:RESTATES*2]->(top:Rule)
WHERE all(x IN relationships(p) WHERE x.basis = 'reviewed')
RETURN [n IN nodes(p) | n.name] AS chain, [x IN relationships(p) | x.agrees] AS agrees,
       [n IN nodes(p) | n.summary] AS says;
