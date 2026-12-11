"""Ask the Tend Law Graph. Read-only; every answer prints its rule id and the fingerprint of the source it quotes.

  python ask.py file --state MI --expense counseling          what one program needs for one expense
  python ask.py file --state OH --state MI --expense counseling   crime in one state, home in another
  python ask.py file --state OH --state MI --step police --step deadline   only those steps
  python ask.py exam                                          where a forensic exam counts instead of a police report
  python ask.py compare --expense counseling                  one expense across all 51 programs
  python ask.py blast --source MI-S18                         what breaks if this saved source changes
  python ask.py trace --rule MI-REPORT-1                      program -> rule -> quote -> saved source
  python ask.py sources                                       which sources carry the most decision rules
"""
import argparse
import textwrap
from pathlib import Path

import relate

STORE = Path(__file__).parent / "store"
STEP_KEYS = {"residency": "residency", "deadline": "filing_deadline", "police": "reporting_requirement",
             "covered": "covered_expense", "caps": "expense_cap", "excluded": "excluded_expense",
             "documents": "required_document", "submit": "submission"}
STEPS = [("residency", "Who can file here"), ("filing_deadline", "Deadline"),
         ("reporting_requirement", "Police report"), ("covered_expense", "Covered"),
         ("expense_cap", "Caps"), ("excluded_expense", "Not covered"),
         ("required_document", "Send these documents"), ("submission", "Where to send it")]


def q(db, cypher, **params):
    return list(db.execute(cypher, params))


def line(r, width=100):
    tag = f"[{r['rule']} | {r['source']} sha256:{r['sha']}]"
    body = textwrap.fill(r["says"], width=width, initial_indent="  - ", subsequent_indent="    ")
    return body + "\n    " + tag


def doc_applies(summary, expense):
    s = summary.lower()
    word = expense.replace("_", " ").split()[0]
    return word in s or not (s.startswith("for ") or s.startswith("if "))


def cmd_file(db, a):
    for st in a.state:
        j = q(db, "MATCH (j:Jurisdiction {code: $s}) RETURN j.name AS name, j.program AS program, j.phone AS phone, "
                  "j.apply_url AS url", s=st)[0]
        print(f"\n=== {j['name']}: {j['program']} (phone {j['phone']})\n    {j['url']}")
        rows = q(db, """
            MATCH (j:Jurisdiction {code: $s})-[:HAS_RULE]->(r:Rule)-[:QUOTES]->(src:Source)
            WHERE r.engine_use <> 'set_aside' AND (
                  r.category IN ['residency', 'filing_deadline', 'reporting_requirement', 'submission', 'required_document']
               OR (r.category IN ['covered_expense', 'expense_cap', 'excluded_expense']
                   AND EXISTS { (r)-->(:Expense {name: $e}) }))
            RETURN r.category AS cat, r.name AS rule, r.summary AS says, src.name AS source,
                   substring(src.sha256, 0, 12) AS sha, r.expense AS expense
            ORDER BY cat, rule""", s=st, e=a.expense)
        wanted = {STEP_KEYS[x] for x in a.step} if a.step else None
        for cat, title in STEPS:
            if wanted and cat not in wanted:
                continue
            part = [r for r in rows if r["cat"] == cat]
            if cat == "required_document":
                part = [r for r in part if r["expense"] == a.expense or doc_applies(r["says"], a.expense)]
            if part:
                print(f"\n  {title}:")
                for r in part:
                    print(line(r))


def cmd_exam(db, a):
    rows = q(db, """
        MATCH (j:Jurisdiction)-[:HAS_RULE]->(r:Rule)-[:ACCEPTS_INSTEAD]->(:ReportAlternative {name: 'forensic_exam'}),
              (r)-[:QUOTES]->(s:Source)
        RETURN j.code AS state, r.name AS rule, r.summary AS says, s.name AS source, substring(s.sha256, 0, 12) AS sha
        ORDER BY state, rule""")
    states = sorted({r["state"] for r in rows})
    print(f"\nA forensic exam counts instead of a police report in {len(states)} programs ({len(rows)} rules):")
    print("  " + ", ".join(states))
    for r in rows:
        print(f"\n{r['state']}")
        print(line(r))


def cmd_compare(db, a):
    rows = q(db, """
        MATCH (j:Jurisdiction)
        OPTIONAL MATCH (j)-[:HAS_RULE]->(c:Rule)-[:COVERS]->(:Expense {name: $e})
        OPTIONAL MATCH (j)-[:HAS_RULE]->(k:Rule)-[:CAPS]->(:Expense {name: $e})
        OPTIONAL MATCH (j)-[:HAS_RULE]->(x:Rule)-[:EXCLUDES]->(:Expense {name: $e})
        RETURN j.code AS state, count(DISTINCT c) AS covered, count(DISTINCT x) AS excluded,
               collect(DISTINCT [k.p_amount_cents, k.p_per, k.p_count_limit]) AS caps
        ORDER BY state""", e=a.expense)
    print(f"\n{a.expense}: covered / capped / excluded in each program")
    print(f"{'state':6}{'covered':9}{'excluded':10}caps")
    for r in rows:
        caps = []
        for amt, per, n in r["caps"]:
            if amt is not None:
                caps.append(f"${amt // 100:,} per {per or '?'}" + (f" (max {n})" if n else ""))
            elif n:
                caps.append(f"max {n} per {per or '?'}")
        print(f"{r['state']:6}{'yes' if r['covered'] else '-':9}{'yes' if r['excluded'] else '-':10}{'; '.join(caps) or '-'}")
    n = sum(1 for r in rows if r["covered"])
    print(f"\n{n} of {len(rows)} programs have a rule saying {a.expense} is covered. A dash means no rule was found, not a no.")


def cmd_blast(db, a):
    s = q(db, "MATCH (s:Source {name: $s})-[:PUBLISHED_FOR]->(j) RETURN s.title AS title, s.url AS url, "
              "s.sha256 AS sha, s.retrieved_at AS at, s.republisher AS rep, j.code AS state", s=a.source)[0]
    print(f"\n{a.source}: {s['title']}\n  {s['url']}\n  saved {s['at']}  sha256 {s['sha']}"
          + ("\n  NOTE: this is a republished copy, not the state's own text" if s["rep"] else ""))
    rows = q(db, """
        MATCH (s:Source {name: $s})<-[:QUOTES]-(r:Rule)
        OPTIONAL MATCH (r)-[:COVERS|CAPS|EXCLUDES|ABOUT]->(e:Expense)
        OPTIONAL MATCH (r)-[:REQUIRES]->(d:Document)
        RETURN r.category AS cat, r.name AS rule, r.engine_use AS use, collect(DISTINCT e.name) AS exp,
               collect(DISTINCT d.name) AS docs ORDER BY cat, rule""", s=a.source)
    dec = sum(1 for r in rows if r["use"] == "decision")
    print(f"\nIf this page changes, {len(rows)} rules need a re-check ({dec} of them drive a decision):")
    by = {}
    for r in rows:
        by.setdefault(r["cat"], []).append(r)
    for cat, rs in by.items():
        extra = sorted({x for r in rs for x in r["exp"] + r["docs"]})
        print(f"  {cat:24} {len(rs):3} rules  {', '.join(r['rule'] for r in rs[:6])}{' ...' if len(rs) > 6 else ''}"
              + (f"\n  {'':24} touches: {', '.join(extra)}" if extra else ""))


def cmd_trace(db, a):
    r = q(db, """
        MATCH (j:Jurisdiction)-[:HAS_RULE]->(r:Rule {name: $r})-[:QUOTES]->(s:Source)
        RETURN j.name AS program, r.summary AS says, r.text AS quote, r.pinpoint AS pin, s.name AS source,
               s.url AS url, s.retrieved_at AS at, s.sha256 AS sha, r.fragment_url AS frag""", r=a.rule)[0]
    print(f"\n{r['program']} -> {a.rule} -> {r['source']}")
    print(textwrap.fill("Plain language: " + r["says"], 100))
    print(textwrap.fill("Verbatim quote: \"" + r["quote"] + "\"", 100, subsequent_indent="  "))
    print(f"Pinpoint: {r['pin']}\nSource: {r['url']}\nSaved: {r['at']}\nsha256: {r['sha']}")
    if r["frag"]:
        print(f"Jump to the quote: {r['frag']}")


def cmd_sources(db, a):
    rows = q(db, """
        MATCH (s:Source)<-[:QUOTES]-(r:Rule {engine_use: 'decision'})
        WITH s, count(r) AS decisions MATCH (s)-[:PUBLISHED_FOR]->(j)
        RETURN j.code AS state, s.name AS source, s.kind AS kind, s.host AS host, decisions
        ORDER BY decisions DESC LIMIT 10""")
    print("\nSources that carry the most decision rules:")
    for r in rows:
        print(f"  {r['state']:3} {r['source']:8} {r['decisions']:3} decisions  {r['kind']:13} {r['host']}")
    rep = q(db, """
        MATCH (j:Jurisdiction)-[:HAS_RULE]->(r:Rule {engine_use: 'decision'})-[:QUOTES]->(s:Source {republisher: true})
        RETURN j.code AS state, count(r) AS n ORDER BY n DESC LIMIT 10""")
    print("\nPrograms whose decision rules lean on a republished copy (Justia or Cornell) instead of the state's own text:")
    for r in rep:
        print(f"  {r['state']:3} {r['n']:3} decision rules")


def main():
    ap = argparse.ArgumentParser(description="Ask the Tend Law Graph (Relate, read-only).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("file"); p.add_argument("--state", action="append", required=True); p.add_argument("--expense", default="counseling")
    p.add_argument("--step", action="append", choices=sorted(STEP_KEYS), help="show only these steps (repeatable)")
    sub.add_parser("exam")
    p = sub.add_parser("compare"); p.add_argument("--expense", default="counseling")
    p = sub.add_parser("blast"); p.add_argument("--source", required=True)
    p = sub.add_parser("trace"); p.add_argument("--rule", required=True)
    sub.add_parser("sources")
    a = ap.parse_args()
    db = relate.connect(str(STORE), read_only=True)
    {"file": cmd_file, "exam": cmd_exam, "compare": cmd_compare, "blast": cmd_blast,
     "trace": cmd_trace, "sources": cmd_sources}[a.cmd](db, a)


if __name__ == "__main__":
    main()
