# Week 3: PyTorch and Neural Networks

## Status
The seven-day learning sequence has been completed locally. The Day 7 mini-project was run successfully.

## Daily topics
1. PyTorch introduction, tensors, shapes, dimensions, indexing and aggregation
2. Reshaping, transpose, squeeze, unsqueeze, stacking, concatenation and broadcasting
3. Autograd, computational graphs, gradients, chain rule and gradient descent
4. Neurons, weights, biases, activation functions and neural-network layers
5. Building a small classification network and producing predictions
6. Training, loss functions, optimizers, epochs, batches and learning rates
7. End-to-end mini-project, evaluation, confusion matrix, saving and reloading a model

## Run the mini-project
From the repository root:

```powershell
python week3/day7_mini_project.py
```

This script requires PyTorch. It generates synthetic classification data, trains a small network, evaluates it on a held-out test split, prints a confusion matrix, saves the model state and verifies that a reloaded model produces identical outputs.

## Scope
This is a neural-network learning exercise, not a Text-to-SQL model. It builds the PyTorch and training foundations needed before NLP and Transformer topics.


## Corrected experiments

- Run `python week3/week3_day6_test.py` for a learning-rate comparison using a validation split and one final test evaluation.
- Run `python week3/day7_experiments.py` to train and compare hidden-layer sizes, batch sizes and learning rates using validation data. The selected configuration is evaluated on the held-out test split.
- The original Day 7 metrics in `results.md` remain historical user-run results and should not be overwritten by the corrected experiment outputs.
