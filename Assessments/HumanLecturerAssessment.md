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

# Week 06 Implementation
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, correct

## Task 2
- Awarded: 0.5b
- Commentary: it would be prefereable to account for code units here - use AST-based parsing for e.g. 1 method:1 chunk option, potentially splitting larger methods per lines like you did; since you are using spliting based on lines, it is good that you mitigate possible context-based information loss by partially overlapping the chunks

## Task 3
- Awarded: 1.5b
- Commentary: great that you employ an embedding model for this, even if a small one (larger, code-oriented model might be difficult or time-consuming for an assignment like this); nice that you take extra care about metadate when storing the embeddings; but for storage, it would have been better to use a specialized vector database

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best

## Task 5
- Awarded: 1b
- Commentary: nice that it worked for most cases; great that you analyse and identify causes of the failing tests

## Bonus 1
- Awarded: 1b
- Commentary: deterministic relevant code + embedding-based similar code retrieval is definitely more reliable choice than what we tried here; mention of relevant tests is a nice touch (that puts you near TDD - test-driven development); careful that this might bloat the context - you might constrain this to dependency depth or context size (you partially mention this when discussing alternatives to top 5 chunks); and feedback loop nicely concludes it; I appreciate the remarks about better chunking - some basic AST-aware chunking is what would have made the Task 2 solution better

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: task 2 - thanks for explicitly discussing the prompts/ vs. skills/ (not) working - I looked up that this may be caused by Copilot version, althought it does not explain why prompts did not work as slash commands - but you did everything right, so good that you found your way around; Why ChatGPT instead of discussing with Codex/Copilot right away? Different model, token saving, more comfortable use? I like your reasoning about not using subagents - thought in your perspective I see maybe space for this in case of tasks/output you do not care about much?

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b

# Week 09 Large Repository
- Awarded: 5b out of 5b
- Commentary: the rude token spike is surprisingly large in your case; nice that with each additional layer of sophistication, you observed some improvement; you are right that unless maximum quality regardless of cost is sought after, basic prompt is as good as any (at least in this case); the rude mostly helps when your agent jams and refuses to respect some rules or constraints (recently, mine refused to stop trying to access external directories despite repeated instructions not to until I wrote 'F*ck!!!'); the grep search is more commonly utilized to search docs/ or similar subfolders, as well as to discover relevant skills; the experiment's size/relevance is limited, the assignment was trying to be mindful of your tokens, hopefully you will keep these approaches in mind in future

## Task 1 - Basic
- Awarded: 1b

## Task 2 - Rude
- Awarded: 1b

## Task 3 - Hierarchic Agents.md
- Awarded: 1b

## Task 4 - Hierarchic Agents.md + Grep
- Awarded: 1b

## Task 5 - Comparison
- Awarded: 1b