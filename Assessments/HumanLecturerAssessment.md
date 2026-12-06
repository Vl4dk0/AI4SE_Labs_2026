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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: nice that you made several striaghtforward but thoughtful inquiries about the requirements and implementation details; careful not to dive too deep, or you can get lost in details that some blackblox technology handles for you; notice how your LLM tried to escape further questioning and tried to move on 'Next, C?'; 'Vladko' in notes had me giggle

## Task 2
- Awarded: 1.5b
- Commentary: the ADR is nicely detailed and has all required sections; the checkout sequence as a concrete example is nice; the Final Decision section should also feature reasoning - I found some in the comparison section, but it best be explicit in dedicated section, it is almost the highlight of the document; cool that you re-iterated and mitigated ugly details like repetition

## Task 3
- Awarded: 2b
- Commentary: cool that the skill sped up the process - that is what we hoped for; it did some things better, some things worse - maybe skill refinement might help mitigate this; not liking concrete aspects of proposed architecture by skill-enabled process is fine - worse is, if it does not match expected detail levels or omits important parts; I hope "Claude clone of Vladko" is not a sentient entity; the skill looks very nice, I appreciate the final section dictating the conversation format; I would be cautions about enumerating the architectures it can propose - it may bias it towards the enumerated architectures over others; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on