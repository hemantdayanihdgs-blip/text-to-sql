# Week 3 Results

## Day 7 mini-project: user-run result

The user ran the end-to-end PyTorch mini-project locally on 2026-12-30.

- Initial test loss: 0.6641969680786133
- Initial test accuracy: 50.833332538604736%
- Final test loss: 0.014538161623879705
- Final test accuracy: 99.16666746139526%
- Correct test predictions: 119 out of 120
- Incorrect test predictions: 1

### Confusion matrix
Rows are actual classes and columns are predicted classes:

```text
[[60, 1],
 [ 0, 59]]
```

### Training loss snapshots
| Epoch | Average training loss |
|---:|---:|
| 10 | 0.0209 |
| 20 | 0.0112 |
| 30 | 0.0074 |
| 40 | 0.0414 |
| 50 | 0.0052 |
| 60 | 0.0050 |

### Model persistence
- Model saved as `week3_day7_model.pth` locally.
- Model loaded successfully.
- Original and reloaded outputs matched: `True`.

### Interpretation
The model learned the synthetic classification rule used to generate the dataset and performed very well on this held-out split. This is not Text-to-SQL accuracy and does not demonstrate natural-language understanding. The dataset follows a simple mathematical rule. These are user-reported local results, not independently reproduced in GitHub Actions.


## Corrected experiment runs: user-reported results

The user reported running the revised Day 6 and Day 7 experiments locally on 2026-12-30.

| Experiment | Training examples | Validation examples | Test examples | Validation accuracy | Test accuracy |
|---|---:|---:|---:|---:|---:|
| Day 6 learning-rate experiment | 210 | 45 | 45 | 100.00% | 95.55% |
| Day 7 configuration experiment | 420 | 90 | 90 | 100.00% | 98.88% |

### Interpretation and limitations

- Both experiments selected configurations using validation performance and reported final performance on a separate test split.
- The validation scores indicate that the selected models classified all examples in their respective validation splits correctly.
- The test scores indicate approximately 43/45 correct predictions for Day 6 and 89/90 for Day 7, based on the displayed rounded percentages.
- The Day 6 and Day 7 percentages should not be treated as a direct head-to-head comparison. The scripts use different generated datasets, sample counts and experiment configurations.
- Both experiments use synthetic labels generated from a simple mathematical rule. High scores demonstrate learning on this controlled exercise, not general-purpose neural-network capability or Text-to-SQL accuracy.
- These values are user-reported local results and have not been independently reproduced in GitHub Actions.
