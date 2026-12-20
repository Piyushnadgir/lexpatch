# LexPatch

**A compiler for Indian notification law.** LexPatch turns amending notifications ("for the words X, substitute Y"; "omit serial no. 12") into exact, dated, verifiable versions of the law, then tells you which of your past decisions a new amendment affects.

> Status: early development. Research tool, not legal advice.

## The problem

Indian customs and tax rules live in thousands of notifications that patch each other. There is no machine-readable "as of date D" version. LLMs asked to rewrite consolidated text get close but not exact (prior work on German statutes reports high similarity but only about half exact matches), and in law, close is wrong.

## The idea

1. **The LLM never writes law text.** It only emits patch operations in a small DSL (`Substitute`, `Omit`, `Insert`).
2. **A deterministic executor applies them.** It is strict: any mismatch raises an error instead of guessing.
3. **Verify by round-trip.** Compiled output is diffed against official consolidated versions, which gives free ground truth.
4. **Every answer carries a proof chain:** entry → amendment id → effective date.

## Architecture

```
gazette PDFs ─▶ parser ─▶ LLM op-extractor ─▶ patch ops (DSL)
                                                  │
                          base text ──▶ deterministic executor ──▶ dated versions
                                                  │                      │
                                       round-trip verifier        as-of-date resolver ─▶ MCP server / API
                                                                         │
                                              past decisions log ─▶ blast-radius engine
```

## Roadmap

- [x] Patch DSL + strict executor + timeline (`as_of(date)`) + tests
- [ ] Week 1: pick corpus (50/2017-Customs lifecycle), confirm ground-truth consolidated versions, hand-label 20 amendments
- [ ] Gazette PDF parsing to structured amendments
- [ ] LLM patch-op extractor + eval vs LLM-rewrite baseline
- [ ] Round-trip verifier and exact-match benchmark
- [ ] As-of-date resolver with proof chain; compare against plain RAG
- [ ] Blast-radius engine over a log of past decisions
- [ ] MCP server and API
- [ ] Write-up and open dataset release

## Metrics we will report

| Metric | Baseline |
|---|---|
| Exact-match consolidation rate | LLM full-text rewrite |
| Patch-op extraction F1 | n/a |
| As-of-date answer accuracy | plain RAG |
| Blast-radius precision / recall | manual audit |

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

```python
from datetime import date
from lexpatch import Amendment, Entry, Substitute, Timeline

base = [Entry("1", {"goods": "Cotton", "rate": "5%"})]
amend = Amendment("A/2019", date(2019, 4, 1), (Substitute("1", "rate", "5%", "7.5%"),))
print(Timeline(base, [amend]).as_of(date(2019, 4, 1))[0].history)  # ['A/2019']
```

## Repo layout

```
src/lexpatch/   dsl.py (ops), executor.py (strict apply + Timeline)
tests/          executor tests
docs/           BRIEF.md, IDE_PROMPT.md
data/           raw/ (gitignored), ground_truth/
```

## License

MIT
