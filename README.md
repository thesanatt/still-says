# Still Says

Louisiana gave crime victims three years to apply. Its application form still says one.

Still Says is a Relate graph of crime victim compensation law for all 50 states and DC. It places every saved source on an authority ladder (statute, regulation, agency guidance, application form), links each lower document to the rule above it, and lists the documents that say something different from the layer above them. When a law changes, it walks down from the changed note and names the forms that still need a reprint.

Demo video (1:39, captions, voiceover): https://youtu.be/Xc_JujnStiM

## Run it in 3 commands

No Python, no keys, no server.

```bash
brew install relatedb/tap/relate          # or: curl -sSfL https://relatedb.ai/install.sh | bash
git clone https://github.com/thesanatt/still-says && cd still-says
relate query -d ./store --read-only < queries/01_still_says.cypher
```

Expected: 5 rows, one per reviewed case (columns trimmed here):

```
state  about                    document_layer    document_says                  law_layer         law_says                                     layers_apart
GA     police report            agency_guidance   not required (sexual assault)  statute           report within 72 hours unless good cause     2
GA     report to authorities    application_form  must be reported               agency_guidance   no police report needed for sexual assault   1
LA     filing period (years)    application_form  1                              statute           3                                            3
MD     police report            application_form  required for all claims        statute           one of six accepted kinds of evidence        3
MO     crime in another state   agency_guidance   apply in that state            statute           Missouri residents may apply in Missouri ... 2
```

Each row also carries both rule ids, the document title and URL, the pinpoint citation, and the first 12 characters of each source's SHA-256.

## Replay the amendment

The law change is one line in one markdown note, recorded as two git tags:

```bash
git diff before-act-684 act-684 -- store/Rule/LA-DEADLINE-1.md
```
```
-p_years: 1
+p_years: 3
```

Then ask the graph what still says the old thing (Python 3.10 or later):

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
python still.py amend before-act-684..act-684
```
```
CHANGED  LA-DEADLINE-1  p_years: 1 -> 3
    Resume Digest of Act 684 (HB 969) on La. R.S. 46:1806(A)(1) | statute | sha256 8ff60513d137

  application form, 1 hop(s) down: Application for Crime Victims Reparations (form revised Feb 2025)
  STILL SAYS:
    "If you are filing later than one year, you must attach a letter of explanation."
    LA-DOC-LATE | saved Oct 3 2026 | sha256 281807360b25
    https://lcle.la.gov/wp-content/uploads/2025/02/01-CVR-APPLICATION-02-19-2025.pdf
```

`amend` reads the changed `p_` lines from `git diff`, then runs `queries/02_reprint.cypher`, a variable-length walk (`-[:RESTATES*1..3]->`) down from the changed rule.

## How it uses Relate

- **Mode:** directory, with the markdown snapshot format. The store is the folder `store/`, committed to this repo with its `.relate/` metadata and marker files.
- **Why this mode:** the question is "which document has not caught up with the law above it", and the answer has to be read by people. In markdown mode every node is a note and every relationship is a wikilink in the note's frontmatter, so a law change is a one-line git diff, and the RESTATES link that matters can be read in any editor. Open `store/Rule/LA-DOC-LATE.md`:

```yaml
RESTATES:
  - agrees: false
    basis: reviewed
    field: filing period (years)
    high: "3"
    low: "1"
    target: "[[Rule/LA-DEADLINE-1]]"
```

- **Relate surfaces used:** the CLI (`relate query --read-only` with `--param`, `relate serve --mcp stdio`), the Python package `relate-db` (build in `build_graph.py` and `derive.py`, read-only queries in `still.py` and `ask.py`), and `relate.viz` with neo4j-viz (`viz.py`).
- Hand edits to a note are read on the next read-only open, which is what makes the git replay work.

## The graph

3,663 nodes and 11,736 relationships.

| Node | Count | What it is |
|---|---|---|
| Jurisdiction | 51 | a state or DC compensation program |
| Rule | 2,730 | one rule, its verbatim quote (note body), pinpoint, summary and typed params (`p_years`, `p_required`, ...) |
| Source | 824 | a saved statute, regulation, agency page, agency PDF or application form, with URL, save date and SHA-256 |
| Authority | 4 | statute (level 0), regulation (1), agency guidance (2), application form (3) |
| Category, Expense, Document, ReportAlternative | 19, 18, 11, 5 | what a rule is about |

| Relationship | Count | Meaning |
|---|---|---|
| `(:Jurisdiction)-[:HAS_RULE]->(:Rule)` | 2,730 | |
| `(:Rule)-[:QUOTES]->(:Source)` | 2,730 | where the quote comes from |
| `(:Source)-[:HAS_AUTHORITY]->(:Authority)` | 824 | which layer the source sits on |
| `(:Authority)-[:CONTROLS]->(:Authority)` | 3 | statute -> regulation -> agency guidance -> application form |
| `(:Rule)-[:RESTATES {field, low, high, agrees, basis}]->(:Rule)` | 105 | a lower rule restating a rule on the next layer up in the same program |
| plus `IN_CATEGORY`, `PUBLISHED_FOR`, `REQUIRES`, `COVERS`, `CAPS`, `EXCLUDES`, `ABOUT`, `ACCEPTS_INSTEAD` | 5,344 | |

RESTATES edges have two bases:
- **reviewed** (5): both quotes read by hand; listed in `data/reviewed_edges.json`. Every headline output uses only these.
- **derived** (100): same program, same category, same topic key, typed values compared. 82 agree. 18 differ and are listed by `python still.py candidates` as **unreviewed candidates**; most are a general rule against its exception (AR, MA, PA, SC, UT, WI), and Virginia's is a known false positive (the page splits the period by crime date).

```
statute --CONTROLS--> regulation --CONTROLS--> agency guidance --CONTROLS--> application form
   ^                                                  ^                              |
   +-------------- RESTATES (agrees: false) ----------+------------------------------+
```

## Queries

| File | What it answers |
|---|---|
| `queries/01_still_says.cypher` | every reviewed case where a lower document differs from a layer above it, with both quotes' sources and how many layers apart |
| `queries/02_reprint.cypher` | `--param rule=...`: every document that restates one rule, by hops down the ladder |
| `queries/03_three_answers.cypher` | two-hop chains of reviewed RESTATES (Georgia: statute, FAQ, form) |
| `queries/04_candidates.cypher` | the 18 unreviewed candidates |
| `queries/05` to `10` | the general law-graph questions: where a forensic exam counts instead of a police report, one program's requirements, the blast radius of one source, load-bearing sources, one expense across all programs, full provenance of one rule |

```bash
relate query -d ./store --read-only --param rule=GA-REPORT-1 < queries/02_reprint.cypher
relate query -d ./store --read-only      # interactive shell; end statements with ;  .quit to exit
```

`still.py` wraps the same queries with the quotes printed:

```bash
python still.py lag                              # the 5 reviewed cases, both quotes, save dates, sha256
python still.py amend before-act-684..act-684    # what changed between two tags, and what still says the old thing
python still.py reprint --rule GA-REPORT-1       # documents that restate one rule, nearest first
python still.py chain --state GA                 # Georgia's rule, worded three ways down the ladder
python still.py verify --source MD-S9            # re-fetch one saved source and compare its sha256 (no store write)
python still.py candidates                       # unreviewed candidates
python ask.py exam                               # 22 programs accept a forensic exam instead of a police report
```

## Use it from an AI agent (MCP)

```bash
relate serve --database ./store --read-only --mcp stdio
```

`mcp.json` holds that config. Any MCP host can connect; with Claude Code:

```bash
claude mcp add still-says -- relate serve --database "$PWD/store" --read-only --mcp stdio
```

Try: "Which Maryland documents disagree with the statute? Give rule ids and sha256 prefixes." The project itself runs no LLM and needs no key; the agent, its model and its key are your own.

## Why a graph

The question is a path: a form, the guidance above it and the statute above that, two or three sources apart, inside one program. The reprint list after a law change is a variable-length walk down from one changed note. In tables this is a recursive self-join over rules, sources and layers; a vector store has no idea which document controls which.

## The five reviewed cases

Sources saved Oct 3 2026. "Re-fetched" is the result of `python still.py verify` on Dec 11 2026.

1. **Louisiana, filing period.** The statute (Act 684 of 2026, La. R.S. 46:1806(A)(1), per its Resume Digest) changed the period from one year to three, effective Aug 1 2026. The application form (rev. Feb 19 2025) says: "If you are filing later than one year, you must attach a letter of explanation." Form: https://lcle.la.gov/wp-content/uploads/2025/02/01-CVR-APPLICATION-02-19-2025.pdf . Re-fetched: the server closed the connection, so the graph keeps the form as saved Oct 3 2026.
2. **Maryland, police report.** The application form (rev. Nov 2021) asks every claimant for a police report or report number. The statute, Md. Code, Crim. Proc. 11-810(b), lists six kinds of evidence the Board accepts. Form: https://gocpp.maryland.gov/wp-content/uploads/cicb-application-instructions-english.pdf . Re-fetched: sha256 matches the copy saved Oct 3 2026.
3. **Missouri, crime in another state.** The program brochure (Rev. 1/2024) says to apply in the state where the crime happened. RSMo 595.020.5 lets Missouri residents apply in Missouri when its conditions are met. Brochure: https://dps.mo.gov/dir/programs/cvc/documents/CVC_Brochure.pdf . Re-fetched: sha256 matches the copy saved Oct 3 2026.
4. and 5. **Georgia, police report.** Three layers word the rule three ways: the statute (O.C.G.A. 17-15-8, report within 72 hours unless good cause), the program FAQ (no police report needed for a sexual assault after May 12 2008), and the application form (the incident must be reported to law enforcement or another listed agency). Run `python still.py chain --state GA` for all three quotes.

## Who it is for

Advocates and legal-aid staff who fill these forms with a survivor, and program offices that reprint forms after a bill passes. A NORC research brief (August 2024) found that incomplete applications were the most common reason for denial (cited from the brief: https://norc.org/content/dam/norc-org/pdf2024/G259_Victim-Comp-Findings-and-Recs-Brief_Final.pdf ).

## Limits

- Two saved sources disagree; the program decides which governs. This is legal information, not legal advice.
- 5 reviewed cases. The 18 derived differences are unreviewed candidates, not findings.
- The Louisiana "before" commit is reconstructed from the wording of the Act 684 digest, not from a saved pre-amendment statute.
- Sources were saved Oct 3 2026. `verify` re-checks one source at a time and never writes to the store.
- The derived comparison reads years, months, days and the required flag; it does not compare dollar caps.

## Where the data lives

- `store/`: the Relate store (markdown mode), notes under `store/<Label>/<name>.md`.
- `data/tend-rules-v1.1.json`: the input dataset, with `data/DATASET.md` and `data/SHA256SUMS`.
- `data/reviewed_edges.json`: the 5 hand-reviewed RESTATES edges.

## Rebuild from data

```bash
python build_graph.py --fresh      # about 60 seconds; builds the store, then runs derive.py
```

A rebuild writes the store at the current law (three years for Louisiana); the two tags hold the replay.

## What is reused, and AI use

- Reused, disclosed: the input dataset is the public Tend verified rules v1.1 (https://github.com/thesanatt/tend), which predates the contest. It is used as input data only.
- Made on Dec 11 2026 for this contest: the authority ladder and RESTATES model, `derive.py`, the store and its git replay, the queries, `still.py`, and the README.
- AI use: the code was written with Claude Code (Anthropic). No LLM runs inside the project.

## License

Code: MIT (`LICENSE`). Data: see `data/DATASET.md`.
