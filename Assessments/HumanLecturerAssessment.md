# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: I like inclusion of non-trivial frameworks (CoT, few-shot); note that few-shot can be combined with any framework; CoT can also be triggered via think tags

## Task 2
- Awarded: 1b
- Commentary: like that you added the model dimension to the experiments, so now we have models x prompts results to play with; notice that with Claude, ICIO failed to deal with line 67, Codex failed with all prompts, and Gemini was only successful with CoT -> they recognized that this is an unsolvable problem, and forced empty result sets; the report is very nice and detailed; I love the boxplot (look up violin plot - it adds some extra information to boxplot)

## Task 3
- Awarded: 1b
- Commentary: nice choice of RCAF1, softening the measure into accounting for anything relevant retrieved would also make it easier to tune a model or prompt; extra cheers for me not knowing this one before

## Task 4
- Awarded: 2b
- Commentary: very nice and detailed; love to see the violin plot; consider testing normality of data samples first and then choosing either parametric or non-parametric test

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: immediately I can see some great design choices - one agent per .py file, tests, I praise usage of UV with pinned library versions; the output file has some nice features - LLM honesty, feature classification (should be also a field for each feature, or reflected in ID naming - it may be difficult, when looking into a specific feature to find its category (you have to scroll up and not miss a heading)), list of covered documents, list of not covered documents ("uncovered" may be confusing - usually, when you uncover something, it means you reveal something hidden - at least in my understanding); the network is pretty elaborate, I appreciate the limitations discussion in report; great that some important steps are deterministic (resolve.py - _drop_untraceable, _union_sources, ..., coverage.py - feedback loop); iteration limit is important
- Breakdown:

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
