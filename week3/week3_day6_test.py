import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

torch.manual_seed(42)

X = torch.randn(300, 3)
scores = 2.0 * X[:, 0] + 1.5 * X[:, 1] - X[:, 2]
y = (scores > 0).long()

indices = torch.randperm(len(X))
train_indices = indices[:210]
validation_indices = indices[210:255]
test_indices = indices[255:]

X_train, y_train = X[train_indices], y[train_indices]
X_validation, y_validation = X[validation_indices], y[validation_indices]
X_test, y_test = X[test_indices], y[test_indices]

print("Training examples:", len(X_train))
print("Validation examples:", len(X_validation))
print("Test examples:", len(X_test))

def build_model():
    return nn.Sequential(
        nn.Linear(3, 16),
        nn.ReLU(),
        nn.Linear(16, 8),
        nn.ReLU(),
        nn.Linear(8, 2)
    )

def train_model(learning_rate, epochs):
    torch.manual_seed(42)
    model = build_model()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    loss_function = nn.CrossEntropyLoss()
    train_loader = DataLoader(
        TensorDataset(X_train, y_train),
        batch_size=32,
        shuffle=True
    )

    for epoch in range(epochs):
        model.train()
        total_loss = 0.0

        for batch_X, batch_y in train_loader:
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = loss_function(outputs, batch_y)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()

    model.eval()
    with torch.no_grad():
        validation_outputs = model(X_validation)
        validation_loss = loss_function(validation_outputs, y_validation).item()
        validation_predictions = torch.argmax(validation_outputs, dim=1)
        validation_accuracy = (validation_predictions == y_validation).float().mean().item()

    return model, validation_loss, validation_accuracy

print("\nLEARNING RATE EXPERIMENTS")
experiments = []

for learning_rate in [0.001, 0.01, 0.1]:
    model, validation_loss, validation_accuracy = train_model(learning_rate, 40)
    experiments.append((validation_loss, learning_rate, validation_accuracy))
    print(
        f"Learning rate: {learning_rate}, "
        f"Validation loss: {validation_loss:.4f}, "
        f"Validation accuracy: {validation_accuracy * 100:.2f}%"
    )

best_validation_loss, best_learning_rate, best_validation_accuracy = min(experiments)

print("\nSELECTED CONFIGURATION")
print("Learning rate:", best_learning_rate)
print("Validation loss:", best_validation_loss)
print("Validation accuracy:", best_validation_accuracy * 100, "%")

final_model, _, _ = train_model(best_learning_rate, 40)
loss_function = nn.CrossEntropyLoss()
final_model.eval()

with torch.no_grad():
    test_outputs = final_model(X_test)
    test_loss = loss_function(test_outputs, y_test).item()
    test_predictions = torch.argmax(test_outputs, dim=1)
    test_accuracy = (test_predictions == y_test).float().mean().item()

print("\nFINAL HELD-OUT TEST RESULT")
print("Test loss:", test_loss)
print("Test accuracy:", test_accuracy * 100, "%")

print("\nDAY 6 COMPLETE")
