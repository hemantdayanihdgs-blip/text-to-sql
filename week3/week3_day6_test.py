
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

torch.manual_seed(42)

print("\n1. CREATING OUR DATASET")

X = torch.randn(300, 3)

scores = (
    2.0 * X[:, 0]
    + 1.5 * X[:, 1]
    - 1.0 * X[:, 2]
)

y = (scores > 0).long()

print("Dataset shape:", X.shape)
print("Labels shape:", y.shape)
print("Class 0:", (y == 0).sum().item())
print("Class 1:", (y == 1).sum().item())


print("\n2. SPLITTING TRAINING AND TESTING DATA")

indices = torch.randperm(len(X))

train_indices = indices[:240]
test_indices = indices[240:]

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

print("Batch size: 32")
print("Number of batches:", len(train_loader))

for batch_X, batch_y in train_loader:
    print("One batch input shape:", batch_X.shape)
    print("One batch label shape:", batch_y.shape)
    break


print("\n4. BUILDING THE MODEL")

model = nn.Sequential(
    nn.Linear(3, 16),
    nn.ReLU(),
    nn.Linear(16, 8),
    nn.ReLU(),
    nn.Linear(8, 2)
)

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
    initial_predictions = torch.argmax(initial_outputs, dim=1)
    initial_accuracy = (initial_predictions == y_test).float().mean()
    initial_loss = loss_function(initial_outputs, y_test)

print("Initial test loss:", initial_loss.item())
print("Initial test accuracy:", initial_accuracy.item() * 100)


print("\n7. TRAINING THE NETWORK")

epochs = 50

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

    if (epoch + 1) % 5 == 0:
        print(
            f"Epoch {epoch + 1}/{epochs}, "
            f"Loss: {average_loss:.4f}"
        )


print("\n8. EVALUATING THE TRAINED NETWORK")

model.eval()

with torch.no_grad():
    test_outputs = model(X_test)

    test_predictions = torch.argmax(test_outputs, dim=1)

    test_loss = loss_function(test_outputs, y_test)

    test_accuracy = (
        test_predictions == y_test
    ).float().mean()

print("Final test loss:", test_loss.item())
print("Final test accuracy:", test_accuracy.item() * 100, "%")


print("\n9. COMPARING BEFORE AND AFTER TRAINING")

print("Initial test loss:", initial_loss.item())
print("Final test loss:", test_loss.item())

print("Initial test accuracy:", initial_accuracy.item() * 100, "%")
print("Final test accuracy:", test_accuracy.item() * 100, "%")


print("\n10. EXAMINING MODEL PREDICTIONS")

for i in range(10):
    print(
        "Actual:", y_test[i].item(),
        "Predicted:", test_predictions[i].item()
    )


print("\n11. EXERCISE: EXPERIMENT WITH LEARNING RATE")

def train_with_learning_rate(learning_rate):
    torch.manual_seed(42)

    experiment_model = nn.Sequential(
        nn.Linear(3, 16),
        nn.ReLU(),
        nn.Linear(16, 8),
        nn.ReLU(),
        nn.Linear(8, 2)
    )

    experiment_optimizer = torch.optim.Adam(
        experiment_model.parameters(),
        lr=learning_rate
    )

    for epoch in range(30):
        experiment_model.train()

        for batch_X, batch_y in train_loader:
            experiment_optimizer.zero_grad()

            outputs = experiment_model(batch_X)

            loss = loss_function(outputs, batch_y)

            loss.backward()

            experiment_optimizer.step()

    experiment_model.eval()

    with torch.no_grad():
        outputs = experiment_model(X_test)
        final_loss = loss_function(outputs, y_test)
        predictions = torch.argmax(outputs, dim=1)
        accuracy = (predictions == y_test).float().mean()

    return final_loss.item(), accuracy.item() * 100


loss_001, accuracy_001 = train_with_learning_rate(0.001)
loss_01, accuracy_01 = train_with_learning_rate(0.01)

print("Learning rate 0.001")
print("Loss:", loss_001)
print("Accuracy:", accuracy_001)

print("\nLearning rate 0.01")
print("Loss:", loss_01)
print("Accuracy:", accuracy_01)


print("\n12. EXERCISE: CHANGE THE NUMBER OF EPOCHS")

print("Current training epochs:", epochs)
print("Try changing epochs to 10, 30, 100 or 200.")
print("Compare the final loss and test accuracy.")


print("\n13. DAY 6 COMPLETE")
