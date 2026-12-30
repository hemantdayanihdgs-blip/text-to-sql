# Week 3: PyTorch and Neural Networks, Beginner's Guide

Week 3 introduces how numerical data is represented as tensors, how a neural network calculates predictions, how errors produce gradients and how training changes model parameters.

**Project connection:** this week is a foundation exercise. The small network learns a synthetic mathematical classification rule. It is not a Text-to-SQL model and does not understand natural language or generate SQL.

## 1. What is PyTorch?

PyTorch is a Python library for tensor computation and machine learning. It provides tensor operations, automatic differentiation and neural-network building blocks.

A **tensor** is a container of numerical values arranged in zero or more dimensions.

| Tensor | Example | Shape |
|---|---|---|
| Scalar | One value | () |
| Vector | [1, 2, 3] | (3,) |
| Matrix | Two-dimensional values | (2, 2) |
| 3D tensor | Stack of matrices | e.g. (2, 3, 4) |

**Shape** tells the size of each dimension. **ndim** is the number of dimensions. **dtype** describes the stored number type, such as float32 or int64.

```mermaid
flowchart TD
 A[PyTorch tensor] --> B{Number of dimensions}
 B -->|0| C[Scalar: one value]
 B -->|1| D[Vector: one axis]
 B -->|2| E[Matrix: rows and columns]
 B -->|3 or more| F[Higher-dimensional tensor]
```

## 2. Tensor indexing and arithmetic

Indexing selects values by position. For a matrix x:

- x[0] selects the first row.
- x[:, 1] selects the second column.
- x[1, 2] selects one value.
- x[:2, :] selects the first two rows.

Arithmetic can be applied element by element when shapes are compatible.

**Aggregation** reduces values into summaries: sum(), mean(), min(), max(), std() and numel(). The dim argument chooses which dimension is reduced. For a matrix with shape (rows, columns), sum(dim=0) adds down rows and returns one value per column; sum(dim=1) adds across each row.

## 3. Reshape, transpose, squeeze, stack and broadcasting

| Operation | Meaning |
|---|---|
| reshape | Organize the same number of elements into a compatible new shape |
| transpose | Swap two dimensions |
| unsqueeze | Add a dimension of size 1 |
| squeeze | Remove dimensions of size 1 |
| cat | Join tensors along an existing dimension |
| stack | Add a new dimension and place tensors along it |
| Broadcasting | Let compatible shapes participate without manually repeating values |
| Matrix multiplication | Multiply compatible matrices using @ or torch.matmul |

```mermaid
flowchart TD
 A[Tensor shape 2 x 3] --> B[unsqueeze]
 B --> C[Shape 1 x 2 x 3]
 A --> D[transpose dimensions 0 and 1]
 D --> E[Shape 3 x 2]
 A --> F[reshape with same 6 elements]
 F --> G[Shape 3 x 2]
```

For matrix multiplication, inner dimensions must match: (3, 4) @ (4, 2) produces (3, 2). Broadcasting aligns dimensions from the right; each pair must be equal or one dimension must be 1.

## 4. Neurons, weights and biases

A **neuron** receives input values, multiplies them by learned **weights**, adds a learned **bias**, then applies an **activation function**.

```text
z = w1*x1 + w2*x2 + ... + wn*xn + b
a = activation(z)
```

- Input: data supplied to the neuron.
- Weight: controls how strongly an input contributes.
- Bias: adjustable offset.
- Activation: transforms the weighted sum.
- Output: value passed to the next layer.

```mermaid
flowchart LR
 A[Input features] --> B[Multiply by weights]
 B --> C[Add bias]
 C --> D[Activation function]
 D --> E[Neuron output]
```

A **layer** is a group of neurons. A **neural network** connects layers. The input layer receives features, hidden layers learn intermediate representations, and the output layer produces scores or predictions.

## 5. Activation functions

| Function | Behaviour | Common use |
|---|---|---|
| ReLU | max(0, x) | Common hidden-layer activation |
| Sigmoid | Maps values to 0 through 1 | Binary probability output |
| Tanh | Maps values to -1 through 1 | Some hidden-layer designs |

Without non-linear activation functions, stacking linear layers is still equivalent to one linear transformation. Non-linear activations let a network learn more complex patterns.

## 6. PyTorch layers and forward propagation

nn.Linear(in_features, out_features) implements a fully connected layer with learned weights and bias. nn.Sequential chains layers in order. A custom class inheriting from nn.Module is useful for a named architecture or custom forward logic.

**Forward propagation** means passing input through the network to calculate outputs.

```mermaid
flowchart TD
 A[Input tensor] --> B[Linear layer]
 B --> C[ReLU]
 C --> D[Hidden linear layer]
 D --> E[ReLU]
 E --> F[Output layer]
 F --> G[Logits / scores]
```

**Logits** are raw output scores before probability conversion. For multi-class classification, argmax selects the class with the highest score. softmax converts logits into values that sum to 1.

## 7. Autograd, gradients and backpropagation

A **derivative** measures how a function's output changes when its input changes. For y = x squared, the derivative is 2x.

A **gradient** generalizes derivatives to many parameters. It tells how the loss changes with each parameter.

PyTorch **autograd** records operations involving tensors with requires_grad=True. Calling loss.backward() calculates gradients and stores them in each parameter's .grad.

```mermaid
flowchart TD
 A[Input and parameters] --> B[Forward operations]
 B --> C[Prediction]
 C --> D[Calculate loss]
 D --> E[loss.backward]
 E --> F[Gradients stored in .grad]
```

- **Computational graph:** recorded operations used by autograd to calculate derivatives.
- **Chain rule:** mathematical rule for differentiating composed functions.
- **Backpropagation:** applies the chain rule through the network from output toward earlier layers.
- **Gradient accumulation:** repeated backward calls add to existing gradients. Training normally calls optimizer.zero_grad() before the next backward pass.
- **detach():** creates a tensor disconnected from the current gradient graph.
- **torch.no_grad():** disables gradient tracking in a block, commonly during evaluation.

## 8. Gradient descent and optimizers

A **loss function** measures prediction error. Training aims to reduce it.

```text
w_new = w_old - learning_rate * gradient
```

The **learning rate** controls the size of parameter updates. Too large can overshoot; too small can make learning slow. An **optimizer** updates weights and biases using gradients. Week 3 uses Adam, which adapts updates using running gradient statistics.

## 9. Training vocabulary

| Term | Beginner explanation |
|---|---|
| Feature | Input variable supplied to a model |
| Label / target | Correct answer the model should learn |
| Prediction | Model output for an input |
| Loss | Numerical error measure |
| Epoch | One full pass through training data |
| Batch | Small group of examples processed together |
| Batch size | Number of examples in a batch |
| Iteration / step | One optimizer update, usually after a batch |
| Training set | Data used to fit model parameters |
| Validation set | Data used to choose settings and compare models |
| Test set | Held-out data for final evaluation |
| Overfitting | Fits training data but generalizes poorly |
| Generalization | Performance on unseen examples |
| Accuracy | Fraction of predictions that are correct |
| Confusion matrix | Table comparing actual and predicted classes |

### Training loop

```mermaid
flowchart TD
 A[Start epoch] --> B[Load a batch]
 B --> C[optimizer.zero_grad]
 C --> D[Forward pass]
 D --> E[Calculate loss]
 E --> F[loss.backward]
 F --> G[optimizer.step]
 G --> H{More batches?}
 H -->|Yes| B
 H -->|No| I[Next epoch]
 I --> J{More epochs?}
 J -->|Yes| A
 J -->|No| K[Evaluate model]
```

## 10. Training, validation and test separation

- Training data updates weights and biases.
- Validation data helps choose learning rate, architecture, batch size and training duration.
- Test data measures final performance after decisions are complete.

```mermaid
flowchart TD
 A[Full labelled dataset] --> B[Split data]
 B --> C[Training set]
 B --> D[Validation set]
 B --> E[Test set]
 C --> F[Fit model weights]
 F --> G[Compare configurations on validation]
 D --> G
 G --> H[Select configuration]
 H --> I[Final held-out test evaluation]
 E --> I
```

Repeatedly choosing configurations based on test performance leaks information from the test set into model selection and makes the final score less trustworthy.

## 11. Evaluation metrics

- **Accuracy:** correct predictions divided by all predictions.
- **Loss:** error according to the chosen loss function.
- **Confusion matrix:** shows how often each actual class was predicted as each class.
- **Seed:** controls random-number generation to improve repeatability. Different seeds can still produce different results.

Week 3's synthetic dataset uses a simple rule to create labels. Its high accuracy is useful for checking that the training process works. It does not measure Text-to-SQL performance.

## 12. Saving and loading a model

A **state dictionary** stores learned model parameters. torch.save(model.state_dict(), path) saves them. To load them, recreate the same architecture and call load_state_dict. Generated .pth files are ignored by Git; keep the code needed to regenerate them in the repository.

## 13. Run Week 3 scripts

Run from the repository root with the PyTorch virtual environment active:

    python week3/week3_day1.py
    python week3/week3_day1_operations.py
    python week3/week3_day1_final.py
    python week3/week3_day1_aggregation.py
    python week3/week3_day2_final.py
    python week3/week3_day3.py
    python week3/week3_day4.py
    python week3/week3_day5_networksample.py
    python week3/week3_day5_neuralnetwork.py
    python week3/week3_day6_test.py
    python week3/day7_experiments.py

The original end-to-end mini-project is also available as week3/day7_mini_project.py. Some scripts are lesson demonstrations and others are experiments. Inspect each output.

## 14. Reported experiment results

week3/results.md records the user-reported corrected results:
- Day 6: 100% validation accuracy and 95.55% test accuracy.
- Day 7: 100% validation accuracy and 98.88% test accuracy.

These runs use different generated datasets and split sizes, so the percentages are not a direct head-to-head comparison. They are synthetic classification results, not Text-to-SQL accuracy.

## 15. How Week 3 connects to the project

A future Text-to-SQL model will use neural-network concepts to process token and embedding representations, learn patterns from examples and produce SQL-related outputs. Week 3 introduced tensors, layers, gradients and training. Week 4 will introduce NLP and Transformer concepts.

```mermaid
flowchart TD
 A[Week 3: tensors and neural-network training] --> B[Week 4: tokens and embeddings]
 B --> C[Attention and Transformers]
 C --> D[Week 5: prompting and evaluation]
 D --> E[Weeks 6-7: fine-tuning experiments]
 E --> F[Later: schema retrieval and Text-to-SQL system]
```

## 16. Revision checklist

- [ ] Explain tensor, shape, ndim and dtype.
- [ ] Explain reshape, transpose, squeeze and unsqueeze.
- [ ] Explain broadcasting and matrix multiplication shapes.
- [ ] Explain neuron, weight, bias and activation.
- [ ] Explain forward propagation and logits.
- [ ] Explain autograd, computational graph and chain rule.
- [ ] Explain why gradients are zeroed before a new batch.
- [ ] Explain loss, optimizer, epoch, batch and learning rate.
- [ ] Explain training, validation and test data.
- [ ] Explain accuracy and confusion matrix.
- [ ] Explain why synthetic classification accuracy is not Text-to-SQL accuracy.
