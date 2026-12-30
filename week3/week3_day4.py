
import torch
import torch.nn as nn

print("\n1. ARTIFICIAL NEURON")

x = torch.tensor([5.0, 8.0])
weights = torch.tensor([0.5, 0.8])
bias = torch.tensor(1.0)

z = torch.sum(x * weights) + bias

print("Inputs:", x)
print("Weights:", weights)
print("Bias:", bias.item())
print("Weighted sum:", z.item())

print("\n2. ACTIVATION FUNCTIONS")

values = torch.tensor([-5.0, -2.0, 0.0, 2.0, 5.0])

print("Inputs:", values)
print("ReLU:", torch.relu(values))
print("Sigmoid:", torch.sigmoid(values))
print("Tanh:", torch.tanh(values))

print("\n3. LINEAR LAYER")

layer = nn.Linear(3, 2)

inputs = torch.tensor([2.0, 4.0, 6.0])
output = layer(inputs)

print("Input:", inputs)
print("Weights:", layer.weight)
print("Bias:", layer.bias)
print("Output:", output)

print("\n4. MULTIPLE NEURONS")

layer = nn.Linear(3, 4)

inputs = torch.tensor([1.0, 2.0, 3.0])
output = layer(inputs)

print("Input shape:", inputs.shape)
print("Output shape:", output.shape)
print("Output:", output)

print("\n5. NEURAL NETWORK LAYERS")

network = nn.Sequential(
    nn.Linear(3, 4),
    nn.ReLU(),
    nn.Linear(4, 2),
    nn.ReLU(),
    nn.Linear(2, 1)
)

inputs = torch.tensor([2.0, 5.0, 7.0])
prediction = network(inputs)

print("Input:", inputs)
print("Prediction:", prediction)

print("\n6. FORWARD PROPAGATION")

class StudentNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(3, 4)
        self.activation = nn.ReLU()
        self.output = nn.Linear(4, 1)

    def forward(self, x):
        x = self.hidden(x)
        x = self.activation(x)
        x = self.output(x)
        return x

model = StudentNetwork()

student_data = torch.tensor([5.0, 85.0, 8.2])
prediction = model(student_data)

print("Student data:", student_data)
print("Predicted CGPA:", prediction.item())

print("\n7. EXERCISE 1: CUSTOM NEURON")

x = torch.tensor([4.0, 6.0, 8.0])
weights = torch.tensor([0.2, 0.5, 0.3])
bias = torch.tensor(2.0)

result = torch.sum(x * weights) + bias

print("Weighted result:", result.item())

print("\n8. EXERCISE 2: CUSTOM ACTIVATION")

x = torch.tensor([-3.0, -1.0, 0.0, 2.0, 4.0])

result = torch.relu(x)

print("Input:", x)
print("Activated output:", result)

print("\n9. EXERCISE 3: BUILD A NETWORK")

model = nn.Sequential(
    nn.Linear(4, 8),
    nn.ReLU(),
    nn.Linear(8, 4),
    nn.ReLU(),
    nn.Linear(4, 1)
)

data = torch.tensor([1.0, 2.0, 3.0, 4.0])
prediction = model(data)

print("Input shape:", data.shape)
print("Prediction:", prediction.item())

print("\n10. EXERCISE 4: BATCH INPUT")

model = nn.Sequential(
    nn.Linear(3, 5),
    nn.ReLU(),
    nn.Linear(5, 1)
)

batch = torch.tensor([
    [5.0, 80.0, 7.5],
    [6.0, 90.0, 8.0],
    [4.0, 70.0, 6.5],
    [8.0, 95.0, 9.0]
])

predictions = model(batch)

print("Batch shape:", batch.shape)
print("Prediction shape:", predictions.shape)
print("Predictions:", predictions)

print("\nWEEK 3 DAY 4 COMPLETE")
