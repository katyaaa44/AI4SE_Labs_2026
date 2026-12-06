# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: nice choice reasonings

## Task 2
- Awarded: 1b
- Commentary: Sol is a powerhouse; I like the comparison; violin plot of individual inference times might have been interesting; there is one aspect in which APE is better than the other two - on line 67, its prediction default to empty results set, whereas the other two return something when they should not

## Task 3
- Awarded: 1b
- Commentary: F1 is a nice choice - it is a usual go-to metric for classification/retrieval tasks, and it combines precision (when I return something, is that something good?) and recall (do I return everything I am supposed to, i.e. did I skip something?); I appreciate the art style in visualisation

## Task 4
- Awarded: 2b
- Commentary: nice analysis, with the winner clearly identified; you used a non-parametric test right away; it is good to test data normality first and based on the result choose either parametric (when data is normally distributed) or non-parametric (otherwise) test for comparing the two data samples

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: batching candidates is a nice detail; the final "Quality review" section is great for auditing the agentic network's abilities; good that you restrict iteration counts; the extraction cache is great for cheap debugging while fingerprint ensures that modified requirements files will be run against LLM again; good that your code explicitly checks agains missing requirements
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
- Commentary: interesting format of recording; seems like you repeatedly asked about weak or interesting points, good job

## Task 2
- Awarded: 1.5b
- Commentary: nice that you re-iterated on the ADR, and explicitly requested adding some sections you found interesting; ADR looks good, great that the reasoning for final decision received adequate attention in separate section

## Task 3
- Awarded: 2b
- Commentary: cool that the skill has the quality checks; it's great that the skill improved both time and quality (even a bit too much, as you say) for you; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on