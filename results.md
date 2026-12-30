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
