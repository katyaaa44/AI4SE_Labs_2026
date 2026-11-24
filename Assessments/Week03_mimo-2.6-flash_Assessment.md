# Assessment by mimo-2.6-flash

# Week 03 Prompting
- Awarded: 4.5b out of 5b
- Commentary: All four tasks are substantively complete: three well-formed frameworks carry over into evaluated predictions, a genuinely implemented alternative metric (Result-Set F1), and a detailed Task 4 report with tables, four visualisations and significance testing. The main deductions are methodological: the Task 4 significance test uses an unpaired two-proportion z-test on aggregate counts despite the prompts answering the same 155 questions (a paired test such as McNemar would be appropriate), significance is tested only on accuracy rather than on the F1 metric values, and no script is provided for the statistical calculations. The PNG charts could not be inspected directly (this model cannot read images); they were judged from their file presence, captions and the numeric tables in the reports.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: Three frameworks are chosen — RTF, CRISP and APE — none of them ROSES or zero-shot, each with its source URL (frompting.com/frameworks/...). Each prompt file contains both the formulated prompt for the Task 2 text-to-SQL problem and an inline rationale stating why the framework was chosen and what output was expected, satisfying both deliverables (prompt data files + choice/source report). Prompts are concrete, constraint-rich (schema adherence, exact question copying, row order, single output CSV) and clearly usable for Task 2.

## Task 2
- Awarded: 1b   (max 1b)
- Commentary: All required artifacts are present: three prediction CSVs (Result-ape/rtf/crisp.csv, 155 rows each, with question and predicted_sql columns), a report mapping each framework to its prompt and prediction file (prompt/model/session metadata), measured wall-clock inference times, and two visualisations (accuracy and time; images not viewable here, judged from report). The comparison is honest and useful — it even checks that the identical RTF/CRISP scores are not file duplication (5/155 queries differ) — and a fresh session per prompt is documented, as the hint required.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: The student proposes Result-Set F1 over row multisets, defends it (partial credit for near-miss result sets versus the all-or-nothing exact accuracy), explicitly argues it complements rather than replaces the original metric, and implements it correctly in evaluate_result_f1.py (multiset intersection, precision/recall/F1, defined edge cases for empty results, invalid SQL and missing predictions). Values are computed for all three Task 2 prediction files, compared in a report with a chart, and the interpretation (APE rises from 0.7742 to 0.8901) is insightful. Minor nit: exact accuracies are hardcoded constants rather than recomputed in code.

## Task 4
- Awarded: 1.5b   (max 2b)
- Commentary: The report delivers tables of accuracy, F1, correct/incorrect counts and times, four visualisations (not viewable in this assessment; judged from captions and tables), a statistical significance analysis with a two-proportion z-test and p-values (APE vs RTF/CRISP significant at p ≈ 0.000009; RTF vs CRISP not significant), explanations tied to each prompt's structure, and an explicit treatment of model (constant) and coding-agent (step counts/times) factors, with appropriate single-run caveats. Points are deducted because the test ignores the paired nature of the design (the same 155 questions per prompt), significance is only analysed for Exact Accuracy and not for the Result-Set F1 metric values, and no code artifact backs the p-values; the causal explanations remain fairly shallow. Overall the task is nonetheless clearly and largely competently completed.