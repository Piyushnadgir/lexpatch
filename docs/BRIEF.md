# LexPatch: Project Brief

## One-liner
A compiler that turns amending Indian notifications into exact, dated, verifiable law versions, plus a blast-radius engine that flags past decisions affected by new (often retrospective) amendments.

## Problem statement
Indian customs and tax rules live in notifications that amend each other. There is no machine-readable as-of-date version. LLM full-text rewriting is close but not exact, and in law close is wrong. How do we compile amendments into exact, verifiable versions, and tell a user which past decisions a new amendment affects?

## Why it is novel (as of Dec 2026, not exhaustive)
- Temporal legal RAG exists for Chinese, German, Korean, Brazilian and EU law.
- No Indian amendment-compilation benchmark found; delegated legislation (notifications amending notifications) is unaddressed.
- Blast-radius analysis over past decisions: no prior work found (thin search; re-check before claiming).
- Technical angle: LLM emits ops, deterministic executor applies, round-trip verified. Beats generative rewriting on exactness by construction.

## Scope v1
Corpus: 50/2017-Customs and its amendments (2017 to superseded by 45/2025-Customs on 1 Nov 2025). Closed lifecycle, clear end date.

## Success metrics
Exact-match consolidation rate; op-extraction F1; as-of-date accuracy vs plain RAG; blast-radius precision/recall.

## Scalability
Output is a versioned dataset plus an API/MCP server. New jurisdictions need a new amendment-grammar adapter. Users: importers, CA firms, ERP vendors, other RAG/agent builders.

## Risks
Gazette PDF parsing; availability and reliability of ground-truth consolidated versions (verify in week 1); not legal advice.

## Week-1 checklist
1. Collect the notification chain for 50/2017-Customs.
2. Locate consolidated versions to use as ground truth.
3. Hand-label 20 amendments into DSL ops.
4. Run the executor on them and measure exact match.
5. Search arXiv/GitHub for "amendment consolidation", "temporal legal RAG India" and note prior art.
