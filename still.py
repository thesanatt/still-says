"""Still Says: find the documents that still say what the law above them no longer says.

Read-only. Every command opens ./store with read_only=True.

  python still.py lag [--state MD]                 every reviewed case where a lower document disagrees with the law above it
  python still.py amend before-act-684..act-684    what changed between two git tags, and which documents below it still say the old thing
  python still.py reprint --rule GA-REPORT-1       the documents that restate one rule, by distance down the authority ladder
  python still.py chain --state GA                 a statute, its guidance and its form, top down
  python still.py verify --source MD-S9            re-fetch one saved source and compare its sha256 (no store write)
  python still.py candidates                       unreviewed: typed values that differ between layers
"""
import argparse
import hashlib
import subprocess
import sys
import textwrap
import urllib.request
from pathlib import Path

import relate

ROOT = Path(__file__).parent
STORE = ROOT / "store"
WIDTH = 92
LAYER = {"statute": "statute", "regulation": "regulation", "agency_guidance": "agency guidance",
         "application_form": "application form"}


def db():
    return relate.connect(str(STORE), read_only=True)


def q(conn, cypher, **params):
    return list(conn.execute(cypher, params))


def wrap(text, indent="    "):
    return textwrap.fill(text, width=WIDTH, initial_indent=indent, subsequent_indent=indent)


def rule(conn, name):
    rows = q(conn, "MATCH (r:Rule {name: $n})-[:QUOTES]->(s:Source)-[:HAS_AUTHORITY]->(a:Authority) "
                   "RETURN r.text AS quote, r.pinpoint AS pin, r.summary AS says, s.name AS source, s.title AS title, "
                   "s.url AS url, s.sha256 AS sha, s.retrieved_at AS saved, a.name AS layer", n=name)
    return rows[0] if rows else None


def saved(iso):
    from datetime import date
    y, m, d = (int(x) for x in iso[:10].split("-"))
    return date(y, m, d).strftime("%b %-d %Y")


def show(r, name, label):
    print(f"  {label} ({LAYER[r['layer']]}), {name}:")
    print(wrap('"' + r["quote"].strip() + '"'))
    print(wrap(f"{r['title']} | saved {saved(r['saved'])} | sha256 {r['sha'][:12]}"))
    print(wrap(r["url"]))


def cmd_lag(a):
    conn = db()
    rows = q(conn, (ROOT / "queries" / "01_still_says.cypher").read_text())
    if a.state:
        rows = [r for r in rows if r["state"] in a.state]
    print(f"{len(rows)} reviewed case{'' if len(rows) == 1 else 's'} where a lower document and the layer above it say different things.\n")
    for r in rows:
        print(f"== {r['state']}: {r['about']}  (layers apart: {r['layers_apart']})")
        show(rule(conn, r["doc_rule"]), r["doc_rule"], "the lower document says")
        show(rule(conn, r["law_rule"]), r["law_rule"], "the layer above it says")
        print()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def cmd_amend(a):
    if ".." not in a.range:
        sys.exit("use A..B, for example before-act-684..act-684")
    old, new = a.range.split("..", 1)
    files = [f for f in git("diff", "--name-only", old, new, "--", "store/Rule").split() if f.endswith(".md")]
    if not files:
        print("No rule notes changed between", old, "and", new)
        return
    conn = db()
    for f in files:
        name = Path(f).stem
        changes = []
        minus = {}
        for line in git("diff", "-U0", old, new, "--", f).splitlines():
            if line.startswith("-p_") and not line.startswith("---"):
                k, v = line[1:].split(":", 1)
                minus[k] = v.strip()
            elif line.startswith("+p_") and not line.startswith("+++"):
                k, v = line[1:].split(":", 1)
                changes.append(f"{k}: {minus.get(k, '(none)')} -> {v.strip()}")
        print(f"CHANGED  {name}  " + ("; ".join(changes) if changes else "(text only)"))
        top = rule(conn, name)
        print(wrap(f"{top['pin']} | {LAYER[top['layer']]} | sha256 {top['sha'][:12]}"))
        print()
        rows = q(conn, (ROOT / "queries" / "02_reprint.cypher").read_text(), rule=name)
        if not rows:
            print("  No document in the graph restates this rule.")
        for r in rows:
            for p in r["passages"]:
                low = rule(conn, p)
                tag = "STILL SAYS" if r["disagrees"] else "agrees"
                print(f"  {LAYER[r['layer']]}, {r['hops_from_changed_rule']} hop(s) down: {r['document']}")
                print(f"  {tag}:")
                print(wrap('"' + low["quote"].strip() + '"'))
                print(wrap(f"{p} | saved {saved(low['saved'])} | sha256 {r['sha']}"))
                print(wrap(r["url"]))
                print()


def cmd_reprint(a):
    conn = db()
    rows = q(conn, (ROOT / "queries" / "02_reprint.cypher").read_text(), rule=a.rule)
    print(f"Documents that restate {a.rule}, nearest first:")
    for r in rows:
        mark = "differs from the rule" if r["disagrees"] else "agrees"
        print(f"  {r['hops_from_changed_rule']} hop(s)  {LAYER[r['layer']]:17} {r['source']:7} {mark}")
        print(wrap(f"{r['document']} | sha256 {r['sha']}", "      "))


def cmd_chain(a):
    conn = db()
    rows = q(conn, (ROOT / "queries" / "03_three_answers.cypher").read_text())
    rows = [r for r in rows if r["chain"][0].startswith(a.state + "-")]
    if not rows:
        print("No reviewed three-layer chain for", a.state)
        return
    for r in rows:
        print(f"{a.state}: one rule, worded three ways down the ladder (top first)\n")
        for name in reversed(r["chain"]):
            x = rule(conn, name)
            print(f"  {LAYER[x['layer']]:17} {name}")
            print(wrap('"' + x["quote"].strip() + '"'))
            print(wrap(f"{x['title']} | sha256 {x['sha'][:12]}"))
            print()


def cmd_verify(a):
    conn = db()
    rows = q(conn, "MATCH (s:Source {name: $n}) RETURN s.url AS url, s.sha256 AS sha, s.retrieved_at AS saved, s.title AS title",
             n=a.source)
    if not rows:
        sys.exit("no such source: " + a.source)
    s = rows[0]
    print(f"{a.source}: {s['title']}\n  {s['url']}\n  saved {saved(s['saved'])}, sha256 {s['sha'][:12]}")
    req = urllib.request.Request(s["url"], headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                                 "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"})
    try:
        body = urllib.request.urlopen(req, timeout=30).read()
    except Exception as e:
        print(f"  could not fetch ({type(e).__name__}); the graph keeps the copy as saved {saved(s['saved'])}")
        return
    now = hashlib.sha256(body).hexdigest()
    if now == s["sha"]:
        print(f"  fetched now: sha256 {now[:12]}, matches the copy saved {saved(s['saved'])}")
    else:
        print(f"  fetched now: sha256 {now[:12]}, changed since {saved(s['saved'])}")


def cmd_candidates(a):
    conn = db()
    rows = q(conn, (ROOT / "queries" / "04_candidates.cypher").read_text())
    print("Unreviewed. Typed values differ between layers. Many are scope differences, not errors.\n")
    for r in rows:
        print(f"  {r['state']}  {r['lower_rule']:14} -> {r['higher_rule']:14} {r['field']}: {r['lower_value']} vs {r['higher_value']}")
    print(f"\n{len(rows)} candidates. None is a claim until both quotes are read.")


def main():
    ap = argparse.ArgumentParser(description="Still Says (Relate, read-only).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lag"); p.add_argument("--state", action="append", help="only these states (repeatable)")
    p = sub.add_parser("amend"); p.add_argument("range")
    p = sub.add_parser("reprint"); p.add_argument("--rule", required=True)
    p = sub.add_parser("chain"); p.add_argument("--state", required=True)
    p = sub.add_parser("verify"); p.add_argument("--source", required=True)
    sub.add_parser("candidates")
    a = ap.parse_args()
    {"lag": cmd_lag, "amend": cmd_amend, "reprint": cmd_reprint, "chain": cmd_chain, "verify": cmd_verify,
     "candidates": cmd_candidates}[a.cmd](a)


if __name__ == "__main__":
    main()
