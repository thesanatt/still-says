# Devpost submission text (Still Says)

## Title
Still Says

## Tagline
Louisiana gave crime victims three years to apply (Act 684, 2026); its own form still says one. A Relate graph of 51 programs that walks statute to form and finds what has not caught up.

## Story

## Inspiration
Crime victim compensation can pay for a forensic exam, counseling, lost wages and a move after a violent crime. The rules live in four kinds of documents: the statute, the regulation, the program's own guidance pages, and the application form a person actually fills in. When a legislature changes the law, the form is the last thing to change.

Louisiana is the clearest case I found. Act 684 of 2026 changed the time to apply from one year to three, effective Aug 1 2026. The state's application form, revised Feb 19 2025 and saved Oct 3 2026, says: "If you are filing later than one year, you must attach a letter of explanation." A survivor in month 14, reading that form, has a real reason to think the chance is gone. A NORC research brief (August 2024) found that incomplete applications were the most common reason for denial, and advocates read these forms with survivors every day.

## What it does
Still Says is a Relate graph of crime victim compensation law for 51 programs: 2,730 rules, each tied to a verbatim quote and to the SHA-256 of the saved source it came from. It adds an authority ladder (statute, regulation, agency guidance, application form) and links each lower rule to the rule it restates on the layer above.

- `queries/01_still_says.cypher` lists every reviewed case where a lower document differs from a layer above it: Louisiana's filing period, Maryland's police-report requirement (the 2021 form asks every claimant for a police report; the statute lists six kinds of evidence), Missouri's rule for crimes in another state, and Georgia, where the statute, the FAQ and the form word the police-report rule three ways.
- `python still.py amend before-act-684..act-684` replays the law change. In this graph Act 684 is one line in one markdown note (`p_years: 1 -> 3`), recorded as two git tags. `amend` reads the diff, then walks down the ladder from the changed rule and prints the form that STILL SAYS one year, with its quote, save date, sha256 and URL.
- `python still.py verify --source MD-S9` re-fetches a saved source and compares its sha256. Tonight the Maryland form and the Missouri brochure both matched the copies saved Oct 3 2026; the Louisiana server closed the connection, so the graph keeps its saved copy.
- Any AI agent can query the same store read-only over Relate's MCP server.

Every answer prints the rule ids and the sha256 prefixes of both sources, so a person can check it against the documents.

## How I built it
- **Relate store in markdown mode.** `store/` is the database and a folder of notes. Every node is a note; every relationship is a wikilink in frontmatter. A law change is a one-line git diff, and the RESTATES link with `agrees: false` is readable in any editor. Hand edits are read on the next read-only open, which is what makes the git replay work.
- **Graph model.** 3,663 nodes and 11,736 relationships. New for this project: Authority nodes with CONTROLS between levels, HAS_AUTHORITY from each of 824 sources, and 105 RESTATES edges with field, low, high, agrees and basis.
- **Two kinds of RESTATES.** 5 are reviewed: both quotes read by hand, listed in `data/reviewed_edges.json`. Every headline output uses only these. 100 are derived by comparing typed values within one program and topic; 18 of those differ and are shown only as unreviewed candidates.
- **Queries.** Four new Cypher files, including a variable-length walk (`-[:RESTATES*1..3]->`) for the reprint list, plus six general law-graph queries.
- **Tools.** `build_graph.py` and `derive.py` build the store with the Relate Python package in about 60 seconds. `still.py` (lag, amend, reprint, chain, verify, candidates) and `ask.py` read it with `read_only=True`. `viz.py` draws any slice with neo4j-viz.

## Challenges I ran into
- Deciding what counts as a finding. Automatic comparison found 23 differences between layers, and most of the automatic ones are a general rule against its exception, not an outdated document. I kept only the 5 cases where I read both quotes as headline results and labeled the rest as unreviewed candidates.
- Replaying a law change honestly. There is no saved copy of Louisiana's pre-amendment statute, so the "before" commit is reconstructed from the wording of the Act 684 digest, and the README says so.
- A read-only open from a fresh clone needs the store's marker files, so they are committed.

## Accomplishments that I'm proud of
- Three commands from clone to result: install Relate, clone, run query 01. No Python, no keys, no server.
- The amendment replay: one changed note, one walk down the graph, one form that still says the old rule.
- Every claim carries two source hashes, and two of the documents were re-checked against the live web tonight.

## What I learned
Which document controls which is a graph question. In a table it is a recursive self-join; here it is a path, and the reprint list after a bill is one variable-length match.

## What's next for Still Says
- Review the 18 candidates and promote or drop each one.
- Re-fetch every saved source on a schedule and record changes as git commits, so a form update shows up as its own diff.
- Send each program office its own reprint list.

## What I used, what I reused, and AI use
- **Relate 1.6:** CLI (`query --read-only` with `--param`, `serve --mcp stdio`), the Python package `relate-db`, markdown snapshot mode, and `relate.viz` with neo4j-viz.
- **Reused, disclosed:** the input dataset is the public Tend verified rules v1.1 (https://github.com/thesanatt/tend), which predates the contest and is used as input data only.
- **Made Dec 11 2026:** the authority ladder and RESTATES model, `derive.py`, the store and its git replay, the queries, `still.py`, the README and the demo video.
- **AI use:** I used Claude Code (Anthropic) to write the code, README and video script with me. No LLM runs inside the project. The MCP example uses the judge's own agent and key.
- Two saved sources disagree; the program decides which governs. This is legal information, not legal advice.

## Built with
relate, cypher, python, neo4j-viz, mcp, git, claude-code

## Links
- Repo: https://github.com/thesanatt/still-says
- Video: https://youtu.be/GuS0s-yXp3w (unlisted, 1:39)
