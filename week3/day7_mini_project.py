import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from pathlib import Path

torch.manual_seed(42)

X = torch.randn(600, 3)
scores = 2.0 * X[:, 0] + 1.5 * X[:, 1] - X[:, 2]
y = (scores > 0).long()

indices = torch.randperm(len(X))
train_indices = indices[:480]
test_indices = indices[480:]

X_train, y_train = X[train_indices], y[train_indices]
X_test, y_test = X[test_indices], y[test_indices]

train_dataset = TensorDataset(X_train, y_train)
train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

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
loss_function = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

model.eval()
with torch.no_grad():
    initial_outputs = model(X_test)
    initial_loss = loss_function(initial_outputs, y_test)
    initial_predictions = torch.argmax(initial_outputs, dim=1)
    initial_accuracy = (initial_predictions == y_test).float().mean()

print("Initial test loss:", initial_loss.item())
print("Initial test accuracy:", initial_accuracy.item() * 100)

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
    if (epoch + 1) % 10 == 0:
        print(f"Epoch {epoch + 1}/{epochs}, Loss: {total_loss / len(train_loader):.4f}")

model.eval()
with torch.no_grad():
    test_outputs = model(X_test)
    test_loss = loss_function(test_outputs, y_test)
    test_predictions = torch.argmax(test_outputs, dim=1)
    test_accuracy = (test_predictions == y_test).float().mean()

print("Final test loss:", test_loss.item())
print("Final test accuracy:", test_accuracy.item() * 100)

confusion_matrix = torch.zeros(2, 2, dtype=torch.int64)
for actual, predicted in zip(y_test, test_predictions):
    confusion_matrix[actual.item(), predicted.item()] += 1
print("Confusion matrix:")
print(confusion_matrix)

model_path = Path(__file__).resolve().parent / "week3_day7_model.pth"
torch.save(model.state_dict(), model_path)
print("Model saved at:", model_path)

loaded_model = ClassificationNetwork()
loaded_model.load_state_dict(torch.load(model_path, map_location="cpu", weights_only=True))
loaded_model.eval()
with torch.no_grad():
    loaded_outputs = loaded_model(X_test)
print("Original and loaded outputs match:", torch.equal(test_outputs, loaded_outputs))

new_examples = torch.tensor([
    [2.0, 1.0, 0.5],
    [-2.0, -1.0, 1.0],
    [1.0, -1.0, 2.0],
    [-1.0, 2.0, -1.0]
])
with torch.no_grad():
    new_outputs = loaded_model(new_examples)
    probabilities = torch.softmax(new_outputs, dim=1)
    new_predictions = torch.argmax(probabilities, dim=1)

print("New example probabilities:")
print(probabilities)
print("New example predictions:", new_predictions)
print("Total trainable parameters:", sum(p.numel() for p in model.parameters()))
print("Week 3 mini-project complete.")
