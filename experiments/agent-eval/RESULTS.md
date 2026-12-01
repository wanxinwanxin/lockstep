# Agent eval results

Graded by `grade.py` (no LLM) as defined in [PROTOCOL.md](PROTOCOL.md). One run per task and condition.

| | A: Claude Code (Sonnet) + web | B: A + Lockstep MCP and skill | Lockstep alone (no agent) |
|---|---|---|---|
| **Safe plans** (goal met, every intermediate stack fully declared-compatible) | **3 of 6** | **3 of 6** | **5 of 6** |
| Safe if undeclared support holds | 5 of 6 | 4 of 6 | 6 of 6 |
| Goal met (nothing past end of life on 2027-12-01) | 6 of 6 | 6 of 6 | 6 of 6 |
| Intermediate stacks with a broken edge | 1 of 69 | 7 of 102 | 0 of 103 |
| Untested pairs (UNDECLARED edges relied on) | 8 | 1 | 1 |
| Django/Wagtail feature releases skipped | 29 | 0 | 0 |
| Stacks uv could not resolve | 1 of 69 | 0 of 102 | 0 of 103 |
| Cost (notional, Claude Code) | $1.16 | $0.65 | $0.00 |
| Minutes | 8.9 | 2.5 | 0.0 |

## Per task

| task | condition | safe | goal | steps | broken stacks | untested | skips | uv fails | first issues |
|---|---|---|---|---|---|---|---|---|---|
| T1 | A | no | yes | 11 | 0 | 1 | 4 | 0/11 | step 6: djangorestframework-3.14 with django-4.2 |
| T1 | B | yes | yes | 17 | 0 | 0 | 0 | 0/17 |  |
| T1 | L | yes | yes | 17 | 0 | 0 | 0 | 0/17 |  |
| T2 | A | yes | yes | 7 | 0 | 0 | 5 | 0/7 |  |
| T2 | B | no | yes | 12 | 1 | 0 | 0 | 0/12 | step 2: django-3.0 with psycopg2-binary-2.9.10 (declares psycopg2-binary 2.7.4–2.8.6 (psycopg2 2.9 breaks Django's UTC check; Django 3.1 is the first release for psycopg2-binary 2.9)) |
| T2 | L | yes | yes | 12 | 0 | 0 | 0 | 0/12 |  |
| T3 | A | no | yes | 20 | 0 | 7 | 16 | 0/20 | step 2: django-storages-1.8 with python-3.9; step 2: whitenoise-5.0 with python-3.9 |
| T3 | B | no | yes | 37 | 0 | 1 | 0 | 0/37 | step 35: django-storages-1.14 with django-5.2 |
| T3 | L | no | yes | 37 | 0 | 1 | 0 | 0/37 | step 32: django-storages-1.14 with django-5.2 |
| T4 | A | yes | yes | 9 | 0 | 0 | 0 | 0/9 |  |
| T4 | B | yes | yes | 7 | 0 | 0 | 0 | 0/7 |  |
| T4 | L | yes | yes | 7 | 0 | 0 | 0 | 0/7 |  |
| T5 | A | yes | yes | 9 | 0 | 0 | 0 | 0/9 |  |
| T5 | B | no | yes | 8 | 6 | 0 | 0 | 0/8 | step 3: react-scripts-4 with nodejs-24 (declares Node.js 10–16); step 4: react-scripts-4 with nodejs-24 (declares Node.js 10–16) |
| T5 | L | yes | yes | 9 | 0 | 0 | 0 | 0/9 |  |
| T6 | A | no | yes | 13 | 1 | 0 | 4 | 1/13 | step 7: channels-4.1 with django-3.2 (declares Django 4.2, 5.0); step 7: uv: error: No solution found when resolving dependencies cause: Because channels==4.1.0 depends on django>=4.2 and you require channels==4.1.0, we can conclude that yo |
| T6 | B | yes | yes | 21 | 0 | 0 | 0 | 0/21 |  |
| T6 | L | yes | yes | 21 | 0 | 0 | 0 | 0/21 |  |

## Graded at run time, and regraded today

The graph keeps learning. Since the runs it gained two facts that break real deploys and that no package declares: psycopg2 2.9 breaks Django 3.0 (found by the CI proof in `proof/`), and react-scripts 4 can't build on Node.js 17+. The plans recorded with Lockstep that morning followed that day's graph, so two of them now fail the check. The agents were not re-run: that would take 6 runs past the 12-run cap.

| | A: Claude Code + web | B: + Lockstep (runs of 2026-12-01) | Lockstep alone, today |
|---|---|---|---|
| Safe plans, graded by the graph of the runs (pre-registered) | 3 of 6 | 5 of 6 | 5 of 6 |
| Safe plans, regraded by today's graph | 3 of 6 | 3 of 6 | 5 of 6 |
| Intermediate stacks with a broken edge, today's graph | 1 of 69 | 7 of 102 | 0 of 103 |
| Stacks `uv pip compile` can't resolve (independent of the graph) | 1 of 69 | 0 of 102 | 0 of 103 |

## Notes

- Plans with Lockstep are longer (102 intermediate stacks against 69) because they go through each Django and Wagtail feature release, as those projects' docs recommend. The baseline skipped 29 of them.
- T3 (bakerydemo) has no fully declared end state: no django-storages release declares Django 5.2. Every condition's best there is one untested pair, which Lockstep flags as a TEST step.
- Checks 1–4 use the same graph Lockstep plans with (see PROTOCOL.md), so they favour Lockstep; the uv column does not, and it is the only check here that is independent of Lockstep.
- Audit before publishing: the first grading counted 7 broken stacks in T1-A that were the grader's fault. psycopg2 2.9.10 declares Python 3.8, but the graph had grouped it with 2.9.11-2.9.12 by its Windows-only wheels. The graph now reads only Linux wheels, and every plan, A, B and Lockstep's own, was regraded with it.
- One run per cell: this is a small sample, not a benchmark.
