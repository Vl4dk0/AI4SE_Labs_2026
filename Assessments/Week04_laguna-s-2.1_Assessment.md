# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a well-structured LangGraph `StateGraph` organized as one function per node, with five LLM-invoking nodes spread across three allowed model ids and several deterministic code nodes. The most notable strength is the deliberate split of responsibility: LLMs classify, extract, dedup, and polish, while code owns id assignment, source unions, priority resolution, and file writing, so a model cannot quietly drop a citation. The feedback loop (coverage_check → extract) is genuinely wired with a conditional edge and an iteration budget, and every OS output spec has a dedicated owner (an agent, a prompt sentence, or a validation step). The main gap is nondeterminism — a second run can group, split, or rank differently — and the cross-category dedup pass operates on short names only, which the report documents honestly. All 14 ANS/OS requirements are met (5 ANS, 9 OS).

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

**ANS1** - `requirements_network/nodes.py:86` (`classify_docs` → `invoke_structured("classify", ...)`) , `:110` (`extract` → `_extract_document` → `invoke_structured("extract", ...)`) , `:186` (`dedup_conflicts` → `invoke_structured("dedup", ...)`) , `:242` (`cross_dedup` → `_ask_cross` → `invoke_structured("cross_dedup", ...)`) , `:276` (`write_document` → `_polish_requirements`/`_polish_blacklist` → `invoke_structured("polish", ...)`) — five distinct node functions each build a message list and invoke an LLM via `llm.py:invoke_structured`, satisfying the "at least 3 agentic nodes" requirement.

**ANS2** - `requirements_network/nodes.py:77` (`load_corpus`), `:132` (`coverage_check`), `:155` (`group_by_category`), `:224` (`fold`), `:253` (`resolve`), `:309` (`assemble`) — these nodes perform file I/O, regex matching, dict/set unions, and deterministic validation with no LLM call; `coverage.py:13` `check_coverage` and `split_retry` are pure functions confirmed by `tests/test_deterministic.py` with no model calls.

**ANS3** - `requirements_network/graph.py:46-50` (`graph.add_conditional_edges("coverage_check", _route_after_coverage, {"extract": "extract", "group_by_category": "group_by_category"})`) and `:63-65` (`_route_after_coverage` returns `"extract"` when `state["pending_doc_ids"]` is non-empty) — the conditional edge back to `extract` plus the `_route_after_coverage` checker form the feedback loop, with `coverage.py:32` `split_retry` enforcing the retry budget.

**ANS4** - `requirements_network/models.py:17-23` (MODELS dict) — distinct model identifiers `gpt-4.1-nano`, `gpt-5-nano`, and `gpt-4o-mini`, all present in the allowed list in `Task_1.md`, used via `llm.py:68` `get_llm` which reads `MODELS[role]`, satisfying "at least 3 different models".

**ANS5** - `requirements_network/graph.py:5` (`from langgraph.graph import END, START, StateGraph`), `:6-7` (`from langgraph.graph.state import CompiledStateGraph`), `:24-27` (`StateGraph(NetworkState)`), `:28-38` (`add_node`), `:40-59` (`add_edge`/`add_conditional_edges`), `:60` (`graph.compile()`) — the network is implemented in LangGraph.

**OS1** - `requirements_network/nodes.py:309` (`assemble`) writes one output file via `Path(state["output_path"]).write_text(markdown)` (`:327-329`), and `render.py:63` `render_document` builds the single Markdown document with grouped requirement sections, a blacklist section, and an appendix; `output/requirements.md` contains the single `# Software requirements` document.

**OS2** - `requirements_network/render.py:28-44` (`assign_ids`) assigns sequential unique `REQ-{index:03d}` identifiers after resolution and before polishing, sorted by category then MoSCoW; `ordered_for_document` (`:47-60`) preserves this order so ids are stable, and the output renders `### REQ-001` … `REQ-220`.

**OS3** - `requirements_network/nodes.py:186` (`dedup_conflicts`) plus `prompts.py:58` (`DEDUP_SYSTEM` instructs hunting paraphrases and returns `duplicate_sets`, `conflicts`, `nonsensical`), and `nodes.py:242` (`cross_dedup`) for cross-category duplicates; `resolve.py:33-56` `fold_categories` and `:107` `finalize_resolution` merge duplicates in code, and the output Blacklist section records dozens of discarded duplicates.

**OS4** - `requirements_network/models.py:139-144` (`RawRequirement.sources` / `StagedRequirement.sources`), `prompts.py:33` (`EXTRACT_SYSTEM` / `extract_user:124` instruct copying the doc_id character-for-character into `sources`), and `resolve.py:125` (`_drop_untraceable` blacklists requirements citing nothing in the corpus); each output requirement renders `- **Sources:** ...` (`render.py:151-156`).

**OS5** - `requirements_network/models.py:139-144` (`RawRequirement.name` — short, not a sentence; `.description` — one paragraph), `prompts.py:33` (`EXTRACT_SYSTEM` defines both fields), and `prompts.py:84` (`POLISH_SYSTEM` rewrites name/description without dropping requirements); `render.py:146-160` `_requirement_block` renders `### REQ-xxx — {name}` followed by the description paragraph.

**OS6** - `requirements_network/models.py:48` (`Priority = Literal["Must", "Should", "Could", "Won\'t"]`), `:49` each requirement carries `priority`, and `render.py:81-117` emits a `## Priority scale` section explaining each level plus the boost rule; each requirement renders `- **Priority:** {priority}` (`render.py:155`).

**OS7** - `requirements_network/prompts.py:84` (`POLISH_SYSTEM` enforces one vocabulary: patron, item, hold, branch, staff) and `:58` (`DEDUP_SYSTEM` asks the judge to flag pairs that cannot both be true as conflicts); `resolve.py:285` (`_resolve_conflicts`) and `:352` (`_compare`) drop contradictions by authority/date or record them as open conflicts, rendered in output (`render.py:162-175`).

**OS8** - `requirements_network/prompts.py:33` (`EXTRACT_SYSTEM` requires returning every distinct obligation and a non-empty `no_requirements_reason` when there are none), `requirements_network/coverage.py:13` (`check_coverage`) verifies each document is cited or has a reason and requeues failures, and `nodes.py:132` (`coverage_check`) closes the loop; `render.py:279-335` renders the appendix listing every document's outcome.

**OS9** - `requirements_network/models.py:205-213` (`BlacklistEntry` with `kind` = duplicate/conflict/nonsensical, `sources`, `reason`), `resolve.py:184-255` (`_merge_duplicates`/`_drop_nonsensical`/`_resolve_conflicts` create blacklist entries), and `render.py:179-214` (`_blacklist_section`) renders a separate `## Blacklist` section with `### Discarded — {name}`, category, original sources, disposition, and explanation; `output/requirements.md` contains this section.
