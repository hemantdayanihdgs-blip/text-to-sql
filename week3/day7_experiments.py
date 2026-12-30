import itertools
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(42)

X = torch.randn(600, 3)
scores = 2.0 * X[:, 0] + 1.5 * X[:, 1] - X[:, 2]
y = (scores > 0).long()

indices = torch.randperm(len(X))
train_indices = indices[:420]
validation_indices = indices[420:510]
test_indices = indices[510:]

X_train, y_train = X[train_indices], y[train_indices]
X_validation, y_validation = X[validation_indices], y[validation_indices]
X_test, y_test = X[test_indices], y[test_indices]

def build_model(hidden_one, hidden_two):
    return nn.Sequential(
        nn.Linear(3, hidden_one),
        nn.ReLU(),
        nn.Linear(hidden_one, hidden_two),
        nn.ReLU(),
        nn.Linear(hidden_two, 2)
    )

def run_experiment(hidden_one, hidden_two, batch_size, learning_rate):
    torch.manual_seed(42)
    model = build_model(hidden_one, hidden_two)
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    loss_function = nn.CrossEntropyLoss()
    loader = DataLoader(
        TensorDataset(X_train, y_train),
        batch_size=batch_size,
        shuffle=True
    )

    for epoch in range(40):
        model.train()
        for batch_X, batch_y in loader:
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = loss_function(outputs, batch_y)
            loss.backward()
            optimizer.step()

    model.eval()
    with torch.no_grad():
        outputs = model(X_validation)
        validation_loss = loss_function(outputs, y_validation).item()
        predictions = torch.argmax(outputs, dim=1)
        validation_accuracy = (predictions == y_validation).float().mean().item()

    return model, validation_loss, validation_accuracy

configurations = list(itertools.product(
    [(16, 8), (24, 12)],
    [32, 64],
    [0.001, 0.01]
))

results = []

print("WEEK 3 DAY 7 CONFIGURATION EXPERIMENTS")
print("Training examples:", len(X_train))
print("Validation examples:", len(X_validation))
print("Held-out test examples:", len(X_test))

for hidden_sizes, batch_size, learning_rate in configurations:
    model, validation_loss, validation_accuracy = run_experiment(
        hidden_sizes[0],
        hidden_sizes[1],
        batch_size,
        learning_rate
    )
    result = {
        "hidden_sizes": hidden_sizes,
        "batch_size": batch_size,
        "learning_rate": learning_rate,
        "validation_loss": validation_loss,
        "validation_accuracy": validation_accuracy
    }
    results.append(result)
    print(
        f"Hidden: {hidden_sizes}, Batch: {batch_size}, LR: {learning_rate}, "
        f"Validation loss: {validation_loss:.4f}, "
        f"Validation accuracy: {validation_accuracy * 100:.2f}%"
    )

best = min(results, key=lambda item: item["validation_loss"])

print("\nBEST VALIDATION CONFIGURATION")
print("Hidden sizes:", best["hidden_sizes"])
print("Batch size:", best["batch_size"])
print("Learning rate:", best["learning_rate"])
print("Validation loss:", best["validation_loss"])
print("Validation accuracy:", best["validation_accuracy"] * 100, "%")

final_model, _, _ = run_experiment(
    best["hidden_sizes"][0],
    best["hidden_sizes"][1],
    best["batch_size"],
    best["learning_rate"]
)

final_model.eval()
loss_function = nn.CrossEntropyLoss()

with torch.no_grad():
    test_outputs = final_model(X_test)
    test_loss = loss_function(test_outputs, y_test).item()
    test_predictions = torch.argmax(test_outputs, dim=1)
    test_accuracy = (test_predictions == y_test).float().mean().item()

print("\nONE-TIME FINAL TEST EVALUATION")
print("Test loss:", test_loss)
print("Test accuracy:", test_accuracy * 100, "%")

def predict(model, examples):
    if not torch.isfinite(examples).all():
        raise ValueError("Input contains NaN or infinite values.")
    model.eval()
    with torch.no_grad():
        logits = model(examples)
        return torch.softmax(logits, dim=1)

valid_examples = torch.tensor([
    [1.0, 2.0, 0.5],
    [-1.0, -2.0, 1.0]
])
print("\nVALID INPUT PREDICTIONS")
print(predict(final_model, valid_examples))

invalid_examples = torch.tensor([[float("nan"), 0.0, 1.0]])

try:
    predict(final_model, invalid_examples)
except ValueError as error:
    print("Invalid input rejected:", error)

print("\nDAY 7 EXPERIMENTS COMPLETE")
