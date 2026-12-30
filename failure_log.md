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
