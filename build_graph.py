"""Build the Still Says store: load the Tend dataset v1.1 into a Relate store in markdown mode,
then add the authority ladder and RESTATES edges (derive.py).

Run: python build_graph.py            (writes ./store)
     python build_graph.py --fresh    (deletes ./store first)
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

import relate

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "tend-rules-v1.1.json"
STORE = ROOT / "store"
REPUBLISHERS = {"law.justia.com", "www.law.cornell.edu"}
EXPENSE_EDGE = {"covered_expense": "COVERS", "expense_cap": "CAPS", "excluded_expense": "EXCLUDES"}


def bootstrap(store):
    # Markdown mode is a store flag set on first open, so the CLI creates the vault once.
    subprocess.run(
        ["relate", "-d", str(store), "--snapshot-format", "markdown",
         "--markdown-body-properties", "text",
         "CREATE (:Meta {name: 'still-says', text: 'Tend Law Graph, built from Tend dataset v1.1.'})"],
        check=True, capture_output=True)


def scalar(v):
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    return json.dumps(v)


def rule_row(r):
    p = r["params"] or {}
    row = {
        "name": r["rule_id"], "jurisdiction": r["jurisdiction"], "category": r["category"],
        "summary": r["summary"], "text": r["quote"], "pinpoint": r["pinpoint"],
        "engine_use": r["engine_use"], "set_aside_reason": r["set_aside_reason"],
        "fragment_url": r["fragment_url"], "source_id": r["source_id"], "expense": r["expense"],
    }
    for k, v in p.items():
        row["p_" + k] = scalar(v)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fresh", action="store_true")
    a = ap.parse_args()
    if a.fresh and STORE.exists():
        shutil.rmtree(STORE)
    if STORE.exists():
        sys.exit(f"{STORE} exists; use --fresh to rebuild")
    d = json.loads(DATA.read_text())
    bootstrap(STORE)
    db = relate.connect(str(STORE))

    jur = []
    for j in d["jurisdictions"]:
        pr = j["program"]
        jur.append({"name": j["name"], "code": j["code"], "program": pr["program_name"], "agency": pr["agency"],
                    "website": pr["website"], "apply_url": pr["apply_url"], "phone": pr["phone"],
                    "statute": pr.get("statute_citation"), "confidence": j["confidence"],
                    "text": j["coverage"].get("notes") or pr["program_name"]})
    db.execute("UNWIND $rows AS j CREATE (:Jurisdiction {name: j.name, code: j.code, program: j.program, "
               "agency: j.agency, website: j.website, apply_url: j.apply_url, phone: j.phone, "
               "statute: j.statute, confidence: j.confidence, text: j.text})", {"rows": jur})

    src = []
    for s in d["sources"]:
        host = urlparse(s["url"]).netloc
        src.append({"name": s["source_id"], "jurisdiction": s["jurisdiction"], "title": s["title"],
                    "kind": s["kind"], "url": s["url"], "retrieved_at": s["retrieved_at"],
                    "sha256": s["sha256"], "host": host, "republisher": host in REPUBLISHERS,
                    "text": s["title"]})
    db.execute("UNWIND $rows AS s MATCH (j:Jurisdiction {code: s.jurisdiction}) "
               "CREATE (src:Source {name: s.name, title: s.title, kind: s.kind, url: s.url, "
               "retrieved_at: s.retrieved_at, sha256: s.sha256, host: s.host, "
               "republisher: s.republisher, text: s.text})-[:PUBLISHED_FOR]->(j)", {"rows": src})

    cats = sorted({r["category"] for r in d["rules"]})
    exps = sorted({r["expense"] for r in d["rules"] if r["expense"]}
                  | {r["params"].get("expense") for r in d["rules"] if isinstance((r["params"] or {}).get("expense"), str)})
    docs = sorted({r["params"].get("document") for r in d["rules"] if r["category"] == "required_document"})
    alts = sorted({a for r in d["rules"] if r["category"] == "reporting_requirement"
                   for a in (r["params"].get("alternatives") or [])})
    db.execute("UNWIND $c AS c CREATE (:Category {name: c, text: c})", {"c": cats})
    db.execute("UNWIND $e AS e CREATE (:Expense {name: e, text: e})", {"e": exps})
    db.execute("UNWIND $d AS d CREATE (:Document {name: d, text: d})", {"d": docs})
    db.execute("UNWIND $a AS a CREATE (:ReportAlternative {name: a, text: 'Accepted instead of a police report: ' + a})", {"a": alts})

    rows = [rule_row(r) for r in d["rules"]]
    keys = sorted({k for row in rows for k in row})
    for row in rows:
        for k in keys:
            row.setdefault(k, None)
    sets = ", ".join(f"{k}: r.{k}" for k in keys if k not in ("jurisdiction", "source_id", "expense"))
    for i in range(0, len(rows), 500):
        db.execute("UNWIND $rows AS r MATCH (j:Jurisdiction {code: r.jurisdiction}) "
                   "MATCH (s:Source {name: r.source_id}) MATCH (c:Category {name: r.category}) "
                   f"CREATE (j)-[:HAS_RULE]->(x:Rule {{{sets}}})-[:QUOTES]->(s) "
                   "CREATE (x)-[:IN_CATEGORY]->(c)", {"rows": rows[i:i + 500]})

    exp_links = []
    for r in d["rules"]:
        e = r["expense"] or (r["params"] or {}).get("expense")
        if isinstance(e, str):
            exp_links.append({"rule": r["rule_id"], "expense": e, "kind": EXPENSE_EDGE.get(r["category"], "ABOUT")})
    for kind in ("COVERS", "CAPS", "EXCLUDES", "ABOUT"):
        part = [x for x in exp_links if x["kind"] == kind]
        db.execute(f"UNWIND $rows AS x MATCH (r:Rule {{name: x.rule}}) MATCH (e:Expense {{name: x.expense}}) "
                   f"CREATE (r)-[:{kind}]->(e)", {"rows": part})
    req = [{"rule": r["rule_id"], "doc": r["params"]["document"]} for r in d["rules"] if r["category"] == "required_document"]
    db.execute("UNWIND $rows AS x MATCH (r:Rule {name: x.rule}) MATCH (d:Document {name: x.doc}) "
               "CREATE (r)-[:REQUIRES]->(d)", {"rows": req})
    acc = [{"rule": r["rule_id"], "alt": a} for r in d["rules"] if r["category"] == "reporting_requirement"
           for a in (r["params"].get("alternatives") or [])]
    db.execute("UNWIND $rows AS x MATCH (r:Rule {name: x.rule}) MATCH (a:ReportAlternative {name: x.alt}) "
               "CREATE (r)-[:ACCEPTS_INSTEAD]->(a)", {"rows": acc})

    counts = list(db.execute("MATCH (n) RETURN labels(n)[0] AS label, count(*) AS n ORDER BY n DESC"))
    rels = list(db.execute("MATCH ()-[r]->() RETURN type(r) AS type, count(*) AS n ORDER BY n DESC"))
    print("nodes:", {c["label"]: c["n"] for c in counts})
    print("relationships:", {c["type"]: c["n"] for c in rels})
    if hasattr(db, "close"):
        db.close()
    del db
    subprocess.run([sys.executable, str(ROOT / "derive.py"), str(STORE), str(ROOT / "data" / "reviewed_edges.json")], check=True)


if __name__ == "__main__":
    main()
