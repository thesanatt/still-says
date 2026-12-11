"""Add the authority ladder and RESTATES edges to an existing store. Usage: python derive.py ./store reviewed_edges.json"""
import json, sys
import relate
store, reviewed = sys.argv[1], sys.argv[2]
db = relate.connect(store)
def q(c, **p): return list(db.execute(c, p))
LEVEL = {"statute": 0, "regulation": 1, "agency_guidance": 2, "application_form": 3}
KIND = {"statute": "statute", "regulation": "regulation", "agency_page": "agency_guidance",
        "agency_pdf": "agency_guidance", "application_form": "application_form"}
q("UNWIND $rows AS a CREATE (:Authority {name: a.name, level: a.level, text: a.text})",
  rows=[{"name": n, "level": l, "text": f"Authority level {l}: {n}"} for n, l in LEVEL.items()])
q("MATCH (a:Authority), (b:Authority) WHERE b.level = a.level + 1 CREATE (a)-[:CONTROLS]->(b)")
for kind, auth in KIND.items():
    q("MATCH (s:Source {kind: $k}) MATCH (a:Authority {name: $a}) CREATE (s)-[:HAS_AUTHORITY]->(a)", k=kind, a=auth)
rows = q("MATCH (j:Jurisdiction)-[:HAS_RULE]->(r:Rule)-[:QUOTES]->(s:Source)-[:HAS_AUTHORITY]->(a:Authority) "
         "WHERE r.engine_use <> 'set_aside' "
         "RETURN j.code AS st, r.name AS name, r.category AS cat, a.level AS lvl, r.expense AS expense, "
         "r.p_years AS years, r.p_days AS days, r.p_months AS months, r.p_from AS frm, r.p_condition AS cond, "
         "r.p_applies_to AS applies, r.p_document AS doc, r.p_required AS required, r.p_scope AS scope, "
         "r.p_amount AS amount, r.p_per AS per, r.p_item AS item, r.p_count_limit AS climit, r.p_expense AS pexp")
def key(r):
    c = r["cat"]
    if c == "filing_deadline": return (r["frm"], r["cond"], r["applies"])
    if c == "expense_cap": return (r["expense"] or r["pexp"], r["per"], r["item"], r["scope"], r["applies"], r["climit"])
    if c == "required_document": return None if r["doc"] in (None, "other") else (r["doc"],)
    if c == "reporting_requirement": return (r["scope"], r["expense"])
    return None
FIELDS = {"filing_deadline": ["years", "months", "days"], "expense_cap": ["amount"],
          "reporting_requirement": ["required"], "required_document": []}
groups = {}
for r in rows:
    k = key(r)
    if k is not None: groups.setdefault((r["st"], r["cat"], k), []).append(r)
edges = []
for (st, cat, k), rs in groups.items():
    lvls = sorted({r["lvl"] for r in rs})
    for low in rs:
        higher = [l for l in lvls if l < low["lvl"]]
        if not higher: continue
        up = max(higher)
        for high in (r for r in rs if r["lvl"] == up):
            e = {"low_rule": low["name"], "high_rule": high["name"], "field": "", "low": "", "high": "", "agrees": True, "basis": "derived"}
            for f in FIELDS[cat]:
                a, b = low[f], high[f]
                if a is not None and b is not None and a != "unspecified" and b != "unspecified" and a != b:
                    e.update(field=f, low=str(a), high=str(b), agrees=False); break
            edges.append(e)
rev = json.load(open(reviewed))
for e in rev:
    e.setdefault("basis", "reviewed"); e.setdefault("agrees", False)
pairs = {(e["low_rule"], e["high_rule"]) for e in rev}
edges = [e for e in edges if (e["low_rule"], e["high_rule"]) not in pairs] + rev
for i in range(0, len(edges), 200):
    q("UNWIND $rows AS e MATCH (l:Rule {name: e.low_rule}) MATCH (h:Rule {name: e.high_rule}) "
      "CREATE (l)-[:RESTATES {field: e.field, low: e.low, high: e.high, agrees: e.agrees, basis: e.basis}]->(h)",
      rows=[{k: e[k] for k in ("low_rule", "high_rule", "field", "low", "high", "agrees", "basis")} for e in edges[i:i+200]])
print("RESTATES:", len(edges), "disagree:", sum(1 for e in edges if not e["agrees"]),
      "reviewed:", sum(1 for e in edges if e["basis"] == "reviewed"))
for e in edges:
    if not e["agrees"]: print("  ", e["low_rule"], "->", e["high_rule"], e["field"], e["low"], "vs", e["high"], e["basis"])
if hasattr(db, "close"): db.close()
