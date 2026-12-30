
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from pathlib import Path

torch.manual_seed(42)

print("\n1. GENERATING THE DATASET")

X = torch.randn(600, 3)

scores = (
    2.0 * X[:, 0]
    + 1.5 * X[:, 1]
    - X[:, 2]
)

y = (scores > 0).long()

print("Dataset shape:", X.shape)
print("Labels shape:", y.shape)
print("Class 0 examples:", (y == 0).sum().item())
print("Class 1 examples:", (y == 1).sum().item())


print("\n2. SPLITTING THE DATASET")

indices = torch.randperm(len(X))

train_indices = indices[:480]
test_indices = indices[480:]

X_train = X[train_indices]
y_train = y[train_indices]

X_test = X[test_indices]
y_test = y[test_indices]

print("Training examples:", len(X_train))
print("Testing examples:", len(X_test))


print("\n3. CREATING BATCHES")

train_dataset = TensorDataset(X_train, y_train)

train_loader = DataLoader(
    train_dataset,
    batch_size=32,
    shuffle=True
)

print("Batch size:", 32)
print("Number of batches:", len(train_loader))


print("\n4. BUILDING THE NEURAL NETWORK")

class ClassificationNetwork(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(3, 16),
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 2)
        )

    def forward(self, x):
        return self.network(x)


model = ClassificationNetwork()

print(model)


print("\n5. DEFINING LOSS AND OPTIMIZER")

loss_function = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)

print("Loss function:", loss_function)
print("Optimizer:", optimizer)


print("\n6. CHECKING INITIAL PERFORMANCE")

model.eval()

with torch.no_grad():
    initial_outputs = model(X_test)

    initial_loss = loss_function(
        initial_outputs,
        y_test
    )

    initial_predictions = torch.argmax(
        initial_outputs,
        dim=1
    )

    initial_accuracy = (
        initial_predictions == y_test
    ).float().mean()

print("Initial loss:", initial_loss.item())
print("Initial accuracy:", initial_accuracy.item() * 100, "%")


print("\n7. TRAINING THE NETWORK")

epochs = 60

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

    average_loss = total_loss / len(train_loader)

    if (epoch + 1) % 10 == 0:
        print(
            f"Epoch {epoch + 1}/{epochs}, "
            f"Loss: {average_loss:.4f}"
        )


print("\n8. EVALUATING THE MODEL")

model.eval()

with torch.no_grad():
    test_outputs = model(X_test)

    test_loss = loss_function(
        test_outputs,
        y_test
    )

    test_predictions = torch.argmax(
        test_outputs,
        dim=1
    )

    test_accuracy = (
        test_predictions == y_test
    ).float().mean()

print("Final test loss:", test_loss.item())
print("Final test accuracy:", test_accuracy.item() * 100, "%")


print("\n9. COMPARING INITIAL AND FINAL PERFORMANCE")

print("Initial loss:", initial_loss.item())
print("Final loss:", test_loss.item())

print("Initial accuracy:", initial_accuracy.item() * 100, "%")
print("Final accuracy:", test_accuracy.item() * 100, "%")


print("\n10. EXAMINING PREDICTIONS")

for i in range(10):
    print(
        "Actual:", y_test[i].item(),
        "Predicted:", test_predictions[i].item()
    )


print("\n11. CREATING A CONFUSION MATRIX")

confusion_matrix = torch.zeros(2, 2, dtype=torch.int64)

for actual, predicted in zip(y_test, test_predictions):
    confusion_matrix[actual.item(), predicted.item()] += 1

print("Rows = Actual classes")
print("Columns = Predicted classes")
print(confusion_matrix)


print("\n12. SAVING THE TRAINED MODEL")

model_path = Path(__file__).resolve().parent / "week3_day7_model.pth"

torch.save(model.state_dict(), model_path)

print("Model saved at:", model_path)


print("\n13. LOADING THE SAVED MODEL")

loaded_model = ClassificationNetwork()

loaded_model.load_state_dict(
    torch.load(
        model_path,
        map_location="cpu",
        weights_only=True
    )
)

loaded_model.eval()

print("Model loaded successfully")


print("\n14. VERIFYING THE LOADED MODEL")

with torch.no_grad():
    loaded_outputs = loaded_model(X_test)

    same_predictions = torch.equal(
        test_outputs,
        loaded_outputs
    )

print("Original and loaded outputs match:", same_predictions)


print("\n15. PREDICTING NEW EXAMPLES")

new_examples = torch.tensor([
    [2.0, 1.0, 0.5],
    [-2.0, -1.0, 1.0],
    [1.0, -1.0, 2.0],
    [-1.0, 2.0, -1.0]
])

with torch.no_grad():
    new_outputs = loaded_model(new_examples)

    probabilities = torch.softmax(
        new_outputs,
        dim=1
    )

    new_predictions = torch.argmax(
        probabilities,
        dim=1
    )

print("New examples:")
print(new_examples)

print("Predicted probabilities:")
print(probabilities)

print("Predicted classes:")
print(new_predictions)


print("\n16. EXERCISE 1: CHANGE THE HIDDEN LAYER")

alternative_model = nn.Sequential(
    nn.Linear(3, 24),
    nn.ReLU(),
    nn.Linear(24, 12),
    nn.ReLU(),
    nn.Linear(12, 2)
)

alternative_output = alternative_model(X_test)

print("Alternative output shape:", alternative_output.shape)


print("\n17. EXERCISE 2: CHANGE THE BATCH SIZE")

alternative_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)

print("New batch size:", 64)
print("New number of batches:", len(alternative_loader))


print("\n18. EXERCISE 3: COUNT MODEL PARAMETERS")

total_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
)

print("Total parameters:", total_parameters)


print("\n19. EXERCISE 4: CHANGE THE LEARNING RATE")

experiment_model = ClassificationNetwork()

experiment_optimizer = torch.optim.Adam(
    experiment_model.parameters(),
    lr=0.001
)

print("Original learning rate:", 0.01)
print("Experiment learning rate:", 0.001)


print("\n20. WEEK 3 MINI-PROJECT COMPLETE")
