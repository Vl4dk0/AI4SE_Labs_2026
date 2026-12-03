# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: An 11-node LangGraph StateGraph (5 LLM nodes, 6 deterministic code nodes) pipeline from corpus loading through classification, extraction, within- and cross-category dedup, deterministic conflict resolution, polishing, and single-file rendering. All 5 ANS and all 9 OS requirements are met; notable strengths are the deterministic coverage feedback loop with a bounded retry budget, code-side merging that keeps source unions and priority rules out of the model's hands, and a rich Blacklist appendix where every discarded candidate carries a category, disposition, and explanation. Total: 5/5 ANS met (2.0) + 9/9 OS met (2.97) = 4.97, reported as 5b.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - requirements_network/nodes.py:86,110,186,242,276 — `classify_docs`, `extract`, `dedup_conflicts`, `cross_dedup`, `write_document`, each calling `invoke_structured(...)` (llm.py:78) — Five distinct graph nodes build a `ChatOpenAI` client and invoke the model via `with_structured_output` (llm.py:83), exceeding the three-agentic-node minimum; all five are registered in graph.py:28-38.

**ANS2** - requirements_network/nodes.py:77,132,155,224,253,309 — `load_corpus`, `coverage_check`, `group_by_category`, `fold`, `resolve`, `assemble` — Six registered nodes perform only file IO, set/regex logic, and merging with no LLM call anywhere in their call graph (coverage.py and resolve.py contain no model invocation), satisfying the deterministic-node requirement.

**ANS3** - requirements_network/graph.py:46-50 — `add_conditional_edges("coverage_check", _route_after_coverage, {"extract": "extract", ...})` with `_route_after_coverage` (graph.py:63-66) — The deterministic `coverage_check` node inspects the `extract` node's output and routes failing documents back to `extract` (with the failure reason added to the prompt, nodes.py:121-122) until the retry budget `MAX_COVERAGE_RETRIES = 2` (models.py:122, coverage.py:32-50) is spent, forming a genuine feedback loop.

**ANS4** - requirements_network/models.py:17-23 — `MODELS = {"classify": "gpt-4.1-nano", "extract": "gpt-5-nano", "dedup": "gpt-5-nano", "cross_dedup": "gpt-5-nano", "polish": "gpt-4o-mini"}` — Three distinct model ids (`gpt-4.1-nano`, `gpt-5-nano`, `gpt-4o-mini`), all from the assignment's allowed list, are routed by role through `get_llm`/`invoke_structured` (llm.py:68-84).

**ANS5** - requirements_network/graph.py:5,25,60 — `from langgraph.graph import END, START, StateGraph`; `StateGraph(NetworkState)` ... `graph.compile()` — The network is built with LangGraph's `StateGraph` using `add_node`, `add_edge`, `add_conditional_edges`, and `compile()` over a `TypedDict` state (state.py:8), then invoked with `graph.invoke(...)` ( __main__.py:29).

**OS1** - requirements_network/nodes.py:314-329 — `assemble` calls `render_document(...)` and `output.write_text(markdown, ...)` — A single renderer builds one Markdown document and the run writes exactly one output file (verified: `output/requirements.md`, one `# Software requirements` document with requirements, blacklist, and appendix sections).

**OS2** - requirements_network/render.py:41-43 — `public = f"REQ-{index:03d}"` inside `assign_ids` — Sequential enumeration over a stable sort guarantees unique `REQ-001...REQ-xxx` ids, and `ordered_for_document` (render.py:47-60) deliberately preserves those ids instead of renumbering; the output shows unique REQ-001 through REQ-141+ ids.

**OS3** - requirements_network/prompts.py:58-71 — `DEDUP_SYSTEM` ("Hunt for duplicates... If implementing one item would already satisfy the other, they are the same requirement") plus `CROSS_DEDUP_SYSTEM` (prompts.py:73-82) — Dedicated within-category and cross-category dedup agents propose duplicate sets that `_merge_duplicates` (resolve.py:184-256) collapses in code (union of sources, max priority), with discarded members recorded as duplicates in the Blacklist.

**OS4** - requirements_network/resolve.py:125-150 — `_drop_untraceable` ("A requirement that cites nothing in the corpus cannot be traced (OS4)") — Every requirement carries a `sources: list[str]` field (models.py:144,170) that the extract prompt forces to copy the doc_id character-for-character (prompts.py:53), the coverage check validates against known documents (coverage.py:53-75), untraceable ones are blacklisted, and each rendered block prints `- **Sources:** ...` (render.py:156).

**OS5** - requirements_network/prompts.py:44-45 — EXTRACT_SYSTEM: "name: a short descriptive name, not a sentence" / "description: one paragraph with the concrete actors, conditions, and numbers from the text" — The `name` and `description` fields (models.py:140-141) are required by the extraction prompt, re-enforced by `POLISH_SYSTEM` (prompts.py:99-100), and rendered as `### REQ-xxx — <name>` followed by a paragraph (render.py:152-159).

**OS6** - requirements_network/render.py:107-117 — `## Priority scale` section rendering `must_line`, `Should`, `Could`, `wont_line`, plus `boost_line` — Each requirement carries a `Priority` (Must/Should/Could/Won't, models.py:48) rendered as `- **Priority:** ...` (render.py:155), and the document explains the full MoSCoW scale and merge/boost rules (confirmed in output/requirements.md:7-16).

**OS7** - requirements_network/prompts.py:84-103 — `POLISH_SYSTEM` vocabulary rules ("patron, not customer... hold, not reserve... branch, for one library location") — A dedicated polish agent normalizes terminology across the whole set, while contradictions are detected by the dedup judge (`conflicts`, prompts.py:67) and resolved deterministically by authority/date ordering (resolve.py:285-376), with genuine ties recorded as visible "Open conflict" notes rather than left contradictory (render.py:162-175).

**OS8** - requirements_network/coverage.py:13-29 — `check_coverage` requiring every document to be cited by some requirement or carry a non-empty `no_requirements_reason`, with `_problem` (coverage.py:53-75) flagging unknown sources — Combined with the extract prompt ("Return one object per distinct obligation", prompts.py:37) and the retry loop, no input document can be silently dropped; the output appendix lists all 20 documents with per-document outcomes and an "Uncovered documents" section confirming full coverage (output/requirements.md:2078-2107).

**OS9** - requirements_network/render.py:179-214 — `_blacklist_section` rendering a `## Blacklist` section with `### Discarded — <name>`, Category, Original sources, Disposition, and explanation — The `BlacklistEntry` model (models.py:205-213) records `kind` (duplicate/conflict/nonsensical) and a `reason` for every discarded candidate from merges, conflict losses, nonsensical judgements, and untraceable sources, and the generated output contains a separate Blacklist section with 50+ entries each explaining why it was discarded and naming the surviving REQ id (output/requirements.md:1584-2076).
