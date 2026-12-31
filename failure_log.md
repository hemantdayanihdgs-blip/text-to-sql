# Failure Log

## Purpose

This file records engineering failures and limitations observed while developing the Text-to-SQL project. It separates measured behaviour from suspected causes and records what should be investigated next.

## FL-001: Fuzzy retrieval rejects substantially reworded questions

**Stage:** Week 2 baseline robustness testing  
**Component:** Natural-language question retrieval in the current prototype  
**Status:** Observed; improvement planned for later semantic retrieval work

### Observation

The 20-case baseline robustness test produced the following results:

- Total test cases: 20
- Supported test cases: 16
- Correct matches: 1
- Wrong matches: 0
- No matches: 19
- Supported match accuracy: 6.25%

The result is based on the user's local run of `tests/baseline_robustness.py`. The screenshot supplied showed the total and supported-question sections. It did not show the unsupported-question breakdown, so no unsupported rejection rate is recorded here.

### Expected behaviour

For a supported question, the system should retrieve the dataset entry whose SQL expresses the same intent, even when the wording differs.

For an unsupported question, the system should reject the input rather than return an unrelated SQL query.

### Actual behaviour

The current retrieval baseline uses Python's `difflib.get_close_matches()` with a cutoff of 0.75. It compares normalized question strings. In this test run, it retrieved the expected dataset entry for only 1 of 16 supported questions and rejected the other 15. It did not return an incorrect dataset ID in the supported tests.

### Likely cause

The baseline relies on surface-level string similarity. It does not represent meaning, synonyms, equivalent sentence structures, or relationships between concepts. A semantically equivalent question can therefore be rejected when its wording differs substantially from the stored question.

### Test-fixture caveat

The expected ID for “Which professor handles the most student registrations?” was set to 31. Dataset entry 31 calculates the total enrollment count handled by each faculty member, returning all faculty members and their counts. It does not itself select only the faculty member with the highest count. This expected mapping is therefore approximate, not an exact semantic match, and should be changed or the dataset should gain a dedicated query before using this case as a strict accuracy test.

The other expected IDs were checked against the repository's current dataset wording and SQL:
- 4: students with CGPA greater than 8.5
- 3: CSE students
- 7: top three students by CGPA
- 11: student count by branch
- 8: total student count
- 9: average CGPA
- 17: courses with at least three credits
- 30: courses with no enrollments
- 25: students not enrolled in a course
- 36: students above their own branch average
- 59: top two students in each branch
- 39: courses above average enrollment count
- 54: previous student's CGPA using LAG
- 21: IT students

### Impact

The current baseline is not reliable for paraphrase-heavy natural-language input. It is useful as a simple retrieval baseline, but it should not be presented as a semantic Text-to-SQL model.

### Action taken

- Added a dedicated robustness test suite.
- Corrected the unsupported-question rejection-rate calculation so it counts only unsupported test cases.
- Audited the expected dataset IDs against the repository dataset.
- Recorded the baseline result in `results.md`.

### Next steps

1. Preserve this baseline result for later comparison.
2. Improve retrieval using semantic representations in the planned later stages.
3. Re-run the same fixed test set after each retrieval change.
4. Keep supported-question accuracy and unsupported-question rejection rate as separate metrics.
5. Review the questionable faculty-registration test mapping before treating it as a strict benchmark.

## FL-002: Execution success does not establish semantic correctness

**Stage:** Week 2 dataset evaluation  
**Component:** `evaluate_dataset.py`  
**Status:** Known evaluation limitation

### Observation

The 70 stored SQL queries executed successfully in the current database during the user's local evaluation.

### Limitation

Execution success only establishes that a query ran against the current SQLite schema. It does not prove that the SQL answers the natural-language question correctly or returns the intended result.

### Action taken

The project documentation distinguishes execution success from semantic correctness. Future evaluation should compare results against trusted reference outputs and account for ordering, ties, and duplicate rows where relevant.


## FL-003: Python statement entered directly into PowerShell

**Stage:** Week 3, Day 7  
**Component:** PyTorch model persistence  
**Status:** Resolved

### Observation
The Python statement `torch.save(model.state_dict(), "model.pth")` was entered directly at the PowerShell prompt and produced a PowerShell parser error.

### Cause
Python source code was confused with a shell command.

### Resolution
The save operation was run from the Python script instead.

### Prevention
Keep Python statements in a `.py` file or Python interpreter. Use PowerShell to launch the script.

## FL-004: PyTorch virtual environment was inactive in a new terminal

**Stage:** Week 3  
**Component:** Python environment  
**Status:** Resolved

### Observation
After the terminal was closed, the new terminal did not have the project virtual environment activated.

### Cause
Activation is scoped to a terminal session.

### Resolution
The existing environment was activated again using the PowerShell activation script.

### Prevention
Activate the environment in every new terminal before running PyTorch scripts.

## FL-005: Local and remote Git histories diverged

**Stage:** Week 3 repository synchronization  
**Component:** Git branch management  
**Status:** Merge completed

### Observation
The local main branch was one commit ahead and eleven commits behind origin/main.

### Cause
Local database changes and remote repository organization commits were created independently.

### Resolution
A backup branch was created, untracked work was stashed, remote changes were fetched and merged, and the stash was restored.

### Prevention
Fetch and inspect branch history before synchronizing. Back up uncommitted and untracked work before merging.

## FL-006: Untracked files temporarily disappeared after stashing

**Stage:** Week 3 repository synchronization  
**Component:** Git stash  
**Status:** Resolved

### Observation
Week 3 scripts and local files disappeared from the VS Code Explorer after `git stash push -u`.

### Cause
The `-u` option stores untracked files in the stash and removes them from the working directory.

### Resolution
The files were restored with `git stash pop`. Git reported that the stash entry was retained when applicable.

### Prevention
Check `git stash list` and understand that stashing untracked files temporarily removes them from the working directory.

## FL-007: Dataset questions did not always specify join semantics

**Stage:** Week 2 dataset audit  
**Component:** Natural-language-to-SQL dataset  
**Status:** Clarified

### Observation
Dataset entries 22 and 28 used INNER JOIN while their wording could imply that students without enrollments should also be included.

### Cause
The wording did not clearly distinguish all students from students with enrollments.

### Resolution
The questions were rewritten to explicitly refer to enrolled students and each enrollment.

### Prevention
Make inclusion and exclusion semantics explicit in natural-language examples, especially for LEFT JOIN and INNER JOIN cases.

## FL-008: Dataset examples 39 and 46 duplicated the same task

**Stage:** Week 2 dataset audit  
**Component:** Dataset coverage  
**Status:** Corrected

### Observation
Entries 39 and 46 both asked for courses with enrollment counts above the average enrollment count.

### Cause
The dataset included a duplicate concept rather than a distinct SQL task.

### Resolution
Entry 46 was changed to use two CTEs to list courses with at least three credits and their enrollment counts.

### Prevention
Review dataset questions and SQL for semantic duplicates, not only duplicate wording.

## FL-009: Week 3 hyperparameter experiments used the test set

**Stage:** Week 3, Day 6  
**Component:** Model evaluation  
**Status:** Corrected in revised experiment

### Observation
The original learning-rate experiment evaluated each learning rate using the test split.

### Cause
The original exercise did not separate model-selection data from final evaluation data.

### Resolution
The revised Day 6 experiment uses training data for weight updates, validation data for learning-rate selection and the test split for one final evaluation.

### Prevention
Do not use the test set to choose hyperparameters, architecture or training duration.

## FL-010: Week 3 configuration exercises did not train the alternative models

**Stage:** Week 3, Day 7  
**Component:** Neural-network experiments  
**Status:** Corrected in additional experiment script

### Observation
The original Day 7 exercises instantiated an alternative hidden-layer model, DataLoader and optimizer but did not train models using those alternative configurations.

### Cause
The exercises demonstrated configuration changes without measuring their effect on learning.

### Resolution
Added `week3/day7_experiments.py`, which trains configurations, compares validation loss and accuracy, selects a configuration using validation data and evaluates the selected configuration on the held-out test split.

### Prevention
An experiment must train the changed configuration and measure its outcome before conclusions are drawn.

## FL-011: SQL execution evaluation did not measure result equivalence

**Stage:** Week 2 and Week 3 audit  
**Component:** SQL evaluation  
**Status:** Initial scorer added

### Observation
The original evaluator counted SQL statements that executed successfully but did not compare their result rows with trusted reference-query results.

### Cause
Execution success and semantic correctness were treated as separate evaluation concerns but only execution was implemented.

### Resolution
Added `score.py` and `tests/test_score.py` to compare query result rows, preserve duplicate rows and optionally enforce row order.

### Limitation
The scorer only compares results against a trusted reference SQL query. It cannot validate whether the reference query itself correctly expresses the natural-language request.

### Prevention
Maintain separate execution and result-equivalence metrics, and review reference SQL before using it as ground truth.

## FL-012: SQL scorer could execute destructive candidate queries

**Stage:** Week 3 evaluation audit  
**Component:** `score.py`  
**Status:** Fixed in scorer

### Observation
The scorer originally executed candidate SQL on an unrestricted SQLite connection. A DELETE statement could modify the database before being counted as an incorrect answer.

### Resolution
The scorer now installs the project's SQLite authorizer before executing either candidate or reference SQL. A regression test attempts DELETE and verifies that the original rows remain.

## FL-013: Empty result sets created false-positive equivalence

**Stage:** Week 3 evaluation audit  
**Component:** `score.py`  
**Status:** Fixed in scorer

### Observation
Two unrelated queries returning zero rows were treated as equivalent because their empty result collections compared equal.

### Resolution
The scorer now treats two empty result sets as inconclusive and scores them as a non-match. A regression test covers this case.

## FL-014: Ranking and sorting comparisons ignored output order

**Stage:** Week 3 evaluation audit  
**Component:** Dataset and SQL scorer  
**Status:** Fixed in benchmark metadata

### Resolution
Dataset entries with an explicitly ordered output now carry an `ordered: true` field. The benchmark runner passes this flag to the scorer so reversed output order is not silently accepted.

## FL-015: Main database did not contain unenrolled-student and empty-course fixtures

**Stage:** Week 3 evaluation audit  
**Component:** `create_database.py`  
**Status:** Added to database creation script; local regeneration required

### Resolution
Added one student with no enrollment and one course with no enrollment. Run `python create_database.py` to add them to the local database.

## FL-016: Baseline demo errors were not fully recorded

**Stage:** Week 3 baseline audit  
**Component:** Fuzzy retrieval demo  
**Status:** Recorded

### Observation
The reported 24-input demo run returned 10 correct answers, 12 wrong answers and 2 no-matches. The separate 16-case unsupported test rejected 5 inputs, a 31.25% rejection rate. The reported failure examples include "less than", "ECE" and "top five".

### Interpretation
The 24-input result is a reported baseline observation, not a result independently reproduced by the scorer in this commit. The 24 original prompts and their trusted reference SQL are needed to reproduce it with `run_scores.py`.

## FL-017: Baseline scorer normalization regex corrupted question text

**Stage:** Week 3 corrected baseline evaluation  
**Component:** `run_scores.py` question normalization  
**Status:** Fixed; corrected run recorded

### Observation

The scorer's normalization expression was previously saved as:

```python
re.sub(r"[^\\w\\s]", "", text)
```

That character class did not express the intended rule for retaining word characters and whitespace. It could remove valid characters from normalized questions, causing retrieval comparisons to fail for reasons unrelated to the retrieval method itself.

### Resolution

Corrected the expression to:

```python
re.sub(r"[^\w\s]", "", text)
```

The corrected file was committed to the repository, pulled locally, and the user reran `python run_scores.py`.

### Corrected-run observation

- Total benchmark inputs: 20
- Correct overall: 5
- Wrong overall: 15
- No match: 15
- Supported questions: 16
- Correct supported answers: 1
- Supported answer accuracy: 6.25%
- Unsupported questions: 4
- Correctly rejected unsupported inputs: 4
- Unsupported rejection rate: 100%
- False positives: 0
- Overall benchmark success rate: 25.0%

The one correctly answered supported question was “Show courses with at least three credits,” matching dataset ID 17. The other 15 supported questions received no match. All four unsupported questions were correctly rejected.

### Interpretation

The corrected run is the clean result to retain for this 20-case scorer benchmark. It shows low supported-question coverage and perfect rejection on this small unsupported set. It does not demonstrate semantic Text-to-SQL generation; the current system remains a fuzzy retrieval baseline.

### Prevention

1. Keep the normalization function identical between the demo and scorer.
2. Add unit tests for punctuation removal, whitespace normalization, and preservation of letters, digits, and underscores.
3. Rerun the fixed benchmark after normalization changes and record the exact test-set version.


## FL-018: Synthetic retrieval stress test exposes poor parameter generalisation

**Stage:** Week 4 diagnostic stress run  
**Component:** Fuzzy question retrieval and fixed SQL example lookup  
**Status:** Observed; root-cause investigation required

### Observation

The user's local diagnostic harness reported:

- CGPA comparison: 5,040 generated, 885 scored, 51 correct, 834 wrong, 2,955 no answer, 1,200 empty-reference cases skipped.
- CGPA between: 1,456 generated, 993 scored, 0 correct, 993 wrong, 359 no answer, 104 empty-reference cases skipped.
- Top/bottom N: 800 generated, 242 scored, 17 correct, 225 wrong, 558 no answer.
- Branch: 90 generated, 19 scored, 12 correct, 7 wrong, 71 no answer.
- Unsupported: 96 generated, 93 refused, 3 answered incorrectly.

Across supported categories, 2,139 cases were scored: 80 correct and 2,059 wrong (3.74% conditional result-equivalence accuracy). Another 3,943 supported cases received no answer and 1,304 empty-reference cases were skipped.

The harness separately reported 3,000 attention cases with zero mismatches and 220 NaN-flagged batches, including 190 deliberately fully masked rows; 300 positional-encoding cases had zero mismatches. The classifier audit was skipped.

### Interpretation

The current runtime retrieves a stored SQL statement by fuzzy matching question text. This architecture does not reliably generalise to arbitrary numeric thresholds or limits. A stored example for CGPA between 8 and 9 is not a general parameterised solution for every possible lower and upper bound. This is a likely architectural limitation, not yet a proven explanation for every individual failure.

The reported retrieval_cases=7482 includes the 96 unsupported cases. The four supported categories account for 7,386 generated cases. Empty reference-result cases were skipped and must not be counted as correct.

### Next investigation

1. Preserve this run as the diagnostic baseline.
2. Inspect the exact synthetic prompt generator, matched dataset IDs, similarity scores and SQL candidate for failed cases.
3. Replace fixed-example-only retrieval for numeric comparisons, ranges and top/bottom N with intent-aware parameter extraction and parameterised SQL templates, while retaining explicit refusal for unsupported intents.
4. Inspect the attention harness's NaN counter and verify finite outputs for all non-fully-masked rows.
5. Rerun the same deterministic test set and compare category-level metrics. Do not claim a 20,000-unique-question benchmark until such a set is built and counted.


## FL-019: Permissive question matching silently ignored constraints

**Stage:** Week 4 project audit  
**Component:** Rule-based question-to-SQL generator  
**Status:** Fixed by replacing permissive matching with strict complete-question patterns

### Observation

Earlier generator behaviour could accept a question containing multiple conditions while only applying one condition. Examples identified in the external audit included year plus CGPA filters, multiple CGPA bounds, branch plus CGPA filters, negation, and aggregate questions with an additional condition. Some unsupported requests could also fall through to a generic student query.

### Resolution

The active generator was changed to use strict full-question matching for a limited set of supported templates. Values are passed as SQL parameters. Questions containing unsupported extra conditions, negation or unrecognized wording are rejected rather than partially interpreted.

### Trade-off

The stricter baseline intentionally rejects some reasonable paraphrases and compound questions. This reduces silent partial answers but does not solve natural-language understanding. Do not expand the rule set indefinitely; Week 5 should evaluate a pretrained model and compare it with this conservative baseline.

### Regression coverage

The updated unit tests cover comparisons, ranges, ranking, branch filters, averages, counts, decimal credits, unsafe requests, compound conditions, excessive ranking limits and extra text. The full unittest discovery command passed in the PR #2 GitHub Actions run.

## FL-020: External audit identified remaining coverage and evaluation gaps

**Stage:** Week 4 external review  
**Component:** End-to-end Text-to-SQL behaviour  
**Status:** Findings recorded; model-stage work pending

### Observation

A second external audit supplied by the project owner reported failures involving year plus CGPA constraints, multiple simultaneous CGPA constraints, conditional aggregates, negation and unsupported hostel-related questions. The audit also reported a large new diagnostic set with substantial wrong and unsafe answers in the then-current implementation.

### Interpretation

These figures are external audit results supplied during project development. They have not been independently reproduced from a committed, versioned test set in this repository and must not be presented as a verified benchmark score.

The findings motivated strict full-question matching and conservative rejection. The strict baseline does not yet support the full set of compound or conditional requests identified by the audit.

### Next steps

1. Preserve the original audit findings as historical evidence.
2. Build a versioned, reproducible test set with reference SQL and explicit supported/unsupported labels.
3. Report execution errors, result-equivalence errors, refusals and unsafe answers separately.
4. Evaluate a pretrained model on an untouched benchmark before tuning.

## FL-021: Small generator simulation passed, but does not establish benchmark accuracy

**Stage:** End of Week 4 simulation  
**Component:** Strict parameterized SQL baseline  
**Status:** Smoke test completed; representative benchmark still required

### Observation

A 24-question local simulation exercised the current generator logic against a temporary in-memory SQLite database with a fixture matching the expected table structure and record counts.

- Supported questions: 12
- Supported questions producing executable SQL: 12
- Unsupported questions: 12
- Unsupported questions correctly rejected: 12
- SQL execution errors: 0

### Scope limitation

The simulation used synthetic sample records, not the repository's committed `database/college.db`. It was a small, manually selected test set and was not a held-out or independently reviewed benchmark. It tests whether selected patterns generate executable SQL and whether selected unsupported prompts are refused. It does not establish general semantic accuracy, robustness or production safety.

### Next steps

Keep this as a smoke-test record. Build a larger fixed benchmark with reviewed reference SQL and separate supported coverage, result equivalence, rejection and safety metrics.
