"""Render a slice of the Tend Law Graph to a standalone HTML page with neo4j-viz.

  python viz.py --state OH --state MI            police-report rules, what they accept instead, their sources
  python viz.py --state MI --expense counseling  one program's counseling rules and the documents they need
Writes docs/graph.html (open it in a browser).
"""
import argparse
from pathlib import Path

import relate
from relate.viz import to_visualization_graph

ROOT = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", action="append", required=True)
    ap.add_argument("--expense")
    ap.add_argument("--out", default=str(ROOT / "docs" / "graph.html"))
    a = ap.parse_args()
    db = relate.connect(str(ROOT / "store"), read_only=True)
    if a.expense:
        res = db.execute("""
            MATCH p = (j:Jurisdiction)-[:HAS_RULE]->(r:Rule)-[:COVERS|CAPS|EXCLUDES|ABOUT|REQUIRES]->(x)
            WHERE j.code IN $s AND (x.name = $e OR (x:Document AND toLower(r.summary) CONTAINS $e))
            OPTIONAL MATCH q = (r)-[:QUOTES]->(:Source)
            RETURN p, q""", {"s": a.state, "e": a.expense})
    else:
        res = db.execute("""
            MATCH p = (j:Jurisdiction)-[:HAS_RULE]->(r:Rule {category: 'reporting_requirement'})-[:QUOTES]->(:Source)
            WHERE j.code IN $s
            OPTIONAL MATCH q = (r)-[:ACCEPTS_INSTEAD]->(:ReportAlternative)
            RETURN p, q""", {"s": a.state})
    g = to_visualization_graph(res)
    html = g.render(height="760px", theme="light")
    Path(a.out).parent.mkdir(exist_ok=True)
    Path(a.out).write_text(html.data)
    print(f"wrote {a.out}: {len(g.nodes)} nodes, {len(g.relationships)} relationships")


if __name__ == "__main__":
    main()
