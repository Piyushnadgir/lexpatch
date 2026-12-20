# Prompt for Cursor / Claude Code / Copilot

Paste this as the first message (or save as `CLAUDE.md` / `.cursorrules`).

---

You are helping me build **LexPatch**, a compiler for Indian notification law. Read `README.md` and `docs/BRIEF.md` first.

## Core principles (never violate)
1. The LLM never writes law text. It only emits patch ops defined in `src/lexpatch/dsl.py`.
2. The executor in `src/lexpatch/executor.py` is deterministic and strict. Mismatches raise `PatchError`. Never add fuzzy matching or silent fixes.
3. Every entry keeps a proof chain (`history`) of amendment ids. Never drop provenance.
4. Correctness is verified by round-trip against official consolidated text, never by "looks right".
5. Pure functions, no mutation of inputs, type hints everywhere, tests for every new behavior.

## Current state
DSL (`Substitute`, `Omit`, `Insert`), executor, `Timeline.as_of(date)`, and tests exist. Python 3.10+, pytest, no runtime dependencies yet.

## Build next, in this order
1. `src/lexpatch/parse/`: gazette PDF to structured amendment text (pdfplumber or PyMuPDF; handle OCR fallback). Output JSON with source spans.
2. `src/lexpatch/extract/`: LLM op-extractor. Input amendment text; output validated DSL ops (JSON schema, reject anything that fails validation). Pluggable provider interface (Anthropic/OpenAI/local).
3. `src/lexpatch/verify/`: round-trip verifier. Compile versions, diff against ground-truth consolidated text in `data/ground_truth/`, report exact-match rate and per-entry diffs.
4. `src/lexpatch/eval/`: benchmark harness comparing (a) op-extraction + executor, (b) LLM full-text rewrite, (c) plain RAG. Output a markdown table.
5. `src/lexpatch/resolve/`: as-of-date query resolver returning answer + proof chain.
6. `src/lexpatch/blast/`: given a CSV log of past decisions (HS code, date, duty applied) and a new amendment, list affected decisions with reason and delta.
7. `src/lexpatch/mcp_server.py`: MCP server exposing `as_of`, `explain`, `blast_radius`.

## Working style
- Small commits, one feature per commit, conventional commit messages.
- Before coding a step, state the plan in 3-5 lines, then implement with tests.
- Ask me only if blocked; otherwise choose the simplest option and note the assumption.
- Do not invent legal content. All test fixtures must be clearly synthetic or cite a real notification id.
