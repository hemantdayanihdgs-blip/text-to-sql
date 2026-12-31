# Project Results

This file records measured results and evaluation notes. Only results actually observed in local runs are recorded.

## Week 2 baseline

### Dataset execution evaluation

| Metric | Observed result |
|---|---:|
| Dataset entries | 70 |
| SQL execution success | 70 |
| SQL execution failures | 0 |
| Execution success rate | 100% |

**Interpretation:** All 70 stored queries executed successfully against the current SQLite database in the reported run. This is execution success, not proof of semantic correctness.

### Fuzzy retrieval robustness evaluation

| Metric | Observed result |
|---|---:|
| Total test cases | 20 |
| Supported test cases | 16 |
| Correct matches | 1 |
| Wrong matches | 0 |
| No matches | 19 |
| Supported match accuracy | 6.25% |

**Interpretation:** The current `difflib.get_close_matches()` baseline retrieved the expected dataset entry for 1 of 16 supported questions. It rejected 15 supported questions and did not return a wrong match in the supported test cases.

The supplied screenshot did not show the unsupported-question breakdown. The unsupported rejection rate is therefore not recorded here.

### Evaluation caveats

- The expected mapping for “Which professor handles the most student registrations?” points to dataset ID 31. That entry returns enrollment totals for each faculty member but does not select the maximum faculty member. Treat this case as an approximate mapping until the test fixture or dataset is corrected.
- The robustness test measures retrieval of an expected dataset ID. It does not execute SQL or compare query results.
- A no-match result is not a wrong SQL result, but it is still a failure to answer a supported question.
- These values are the initial baseline and should be retained unchanged for comparison with later retrieval methods.

## Future experiment record

Add new experiments below with the date, code/configuration, fixed test-set version, measured metrics, and relevant caveats. Do not replace earlier results.


## Week 3 baseline demo evaluation

A 24-input demo run was reported with the following outcome:

| Metric | Reported result |
|---|---:|
| Inputs | 24 |
| Correct answers | 10 |
| Wrong answers | 12 |
| No match | 2 |
| Correct-answer percentage | 41.67% |

The percentage counts only correct answers as correct; wrong answers and no-matches are both failures.

A separate 16-case unsupported-input evaluation was reported as 5 correctly rejected, giving a 31.25% unsupported rejection rate.

Reported failure examples include "less than", "ECE" and "top five". These observations are recorded as externally reported results and have not yet been independently reproduced. The exact 24 prompts and trusted reference SQL are required for a reproducible scorer run.

## Week 3 corrected 20-case baseline scorer run

**Status:** Reported from the user's local run after the question-normalization regex was corrected.

| Metric | Observed result |
|---|---:|
| Total benchmark inputs | 20 |
| Correct overall | 5 |
| Wrong overall | 15 |
| No match | 15 |
| Supported questions | 16 |
| Correct supported answers | 1 |
| Supported answer accuracy | 6.25% |
| Unsupported questions | 4 |
| Correctly rejected unsupported inputs | 4 |
| Unsupported rejection rate | 100% |
| False positives on unsupported inputs | 0 |
| Overall benchmark success rate | 25.0% |

**Interpretation:** The five overall correct outcomes consist of one correctly answered supported question and four correctly rejected unsupported questions. For supported questions, the baseline answered only 1 of 16 correctly; the other 15 received no match. All four unsupported inputs were rejected, with no false positives.

The only supported question scored as correct was “Show courses with at least three credits,” which matched dataset ID 17. The benchmark therefore confirms that the current fuzzy retrieval baseline is conservative on unsupported inputs but has very poor coverage of supported paraphrases.

**Evaluation boundary:** This is a fuzzy retrieval baseline using `difflib.get_close_matches()` and result-equivalence scoring against the benchmark's reference SQL. It is not a trained semantic Text-to-SQL model, and the score does not establish general SQL-generation ability. The result was supplied from the user's local run and has not been independently executed by the repository maintainer.

**Normalization correction:** This run was performed after correcting the normalization expression in `run_scores.py` to `re.sub(r"[^\w\s]", "", text)`, matching the intended removal of punctuation while retaining word characters and whitespace. The earlier malformed character class could remove valid text characters and invalidate the comparison, so only this corrected run should be used as the clean 20-case scorer result.



## Week 4 retrieval and component stress diagnostic

**Status:** Reported from the user's local Windows/VS Code run. The portable diagnostic harness is a first-pass synthetic stress test, not a 20,000-unique-question benchmark.

### Retrieval stress results

| Category | Generated | Scored | Correct | Wrong | No answer | Empty reference skipped |
|---|---:|---:|---:|---:|---:|---:|
| CGPA comparison | 5,040 | 885 | 51 | 834 | 2,955 | 1,200 |
| CGPA between | 1,456 | 993 | 0 | 993 | 359 | 104 |
| Top/bottom N | 800 | 242 | 17 | 225 | 558 | 0 |
| Branch | 90 | 19 | 12 | 7 | 71 | 0 |
| **Total supported categories** | **7,386** | **2,139** | **80** | **2,059** | **3,943** | **1,304** |

Among scored supported cases, 80 of 2,139 were correct (3.74% conditional result-equivalence accuracy). This is not accuracy across all generated inputs.

### Unsupported-query stress results

| Metric | Observed |
|---|---:|
| Generated unsupported cases | 96 |
| Correctly refused | 93 |
| Answered incorrectly | 3 |
| Refusal rate | 96.88% |

### Neural component stress results

| Component | Cases | Mismatches | Additional observation |
|---|---:|---:|---|
| Attention | 3,000 | 0 | 220 batches flagged as containing NaNs; 190 deliberately fully masked rows |
| Positional encoding | 300 | 0 | None reported |

The attention NaN counter requires follow-up. Zero mismatches does not establish that all outputs were finite.

### Interpretation and limitations

- The four supported retrieval categories generated 7,386 cases. The harness's printed retrieval_cases=7482 includes an additional 96 unsupported cases.
- 2,139 supported cases had non-empty reference results and were scored. Empty-reference cases are inconclusive and were skipped, not counted as correct.
- Fixed stored-SQL fuzzy retrieval cannot reliably substitute arbitrary numeric values or construct new SQL. The 0% CGPA-between result is consistent with this limitation, but individual prompts and matched IDs are needed to confirm exact causes.
- The classifier audit was not run.
- These results are a diagnostic baseline, not a broad real-world benchmark and not evidence of general Text-to-SQL capability.


## End-of-Week-4 strict-generator simulation

**Status:** Assistant-run local simulation using the current generator logic and a temporary in-memory SQLite fixture. This was not run against the committed `database/college.db`.

| Metric | Observed |
|---|---:|
| Total questions | 24 |
| Supported questions | 12 |
| Supported questions generating executable SQL | 12 |
| Unsupported questions | 12 |
| Unsupported questions correctly rejected | 12 |
| SQL execution errors | 0 |

The fixture contained 11 sample students, 4 faculty members, 7 courses and 15 enrollments. The records were synthetic. The test covered CGPA comparisons and ranges, top/bottom ranking, branch filtering, averages, counts, all-student listing, course-credit filtering, and selected unsupported or compound requests.

**Interpretation:** 12/12 selected supported prompts executed and 12/12 selected unsupported prompts were rejected. This is a small smoke test, not a representative benchmark and not a general Text-to-SQL accuracy score. It must not be combined with the historical fuzzy-retrieval metrics or the externally supplied audit figures.

## Week 4 external audit findings and status

The project owner supplied two external audits reporting failures in compound conditions, negation, conditional aggregation and unsupported requests. The findings informed the strict full-question matching change recorded in FL-019 and FL-020.

The external audit numbers are not independently reproduced from a committed versioned test set. They are retained as diagnostic history, not as verified project benchmark scores.

## Current evaluation position

- The strict generator has focused unit-test coverage and passed the full unittest discovery run in the PR #2 GitHub Actions check.
- The small 24-question simulation passed within its stated synthetic-fixture scope.
- No pretrained Text-to-SQL model has yet been evaluated.
- No Spider exact-match or execution-accuracy score exists yet.
- No representative held-out benchmark score should currently be claimed.
