# Week 4 Results

## Day 7 practical NLP mini-project

The Day 7 script trains a small Transformer encoder classifier to predict one of four simplified SQL-related intent categories: SELECT, FILTER, AGGREGATE and ORDER.

**Status:** Script and documentation committed. Local execution results have not yet been supplied, so no accuracy or loss values are recorded here.

### Evaluation limitations

- The dataset contains 32 hand-written examples.
- The 75/25 split is random and not stratified.
- Vocabulary construction happens before the split.
- The test set is very small.
- The task is intent classification, not SQL generation.
- Softmax confidence is not calibrated confidence.

Do not interpret this experiment's test accuracy as Text-to-SQL accuracy. Record actual user-run loss, accuracy, environment and any code changes here after running the script.


## Project baseline status at the end of Week 4

The Week 4 classifier remains an educational intent-classification exercise. It is not the active SQL generator and no reliable classifier accuracy has been supplied. The repository's active rule-based SQL baseline and its separate smoke-test results are documented in the root [results.md](../results.md).
