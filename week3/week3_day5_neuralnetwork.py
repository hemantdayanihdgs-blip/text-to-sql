"""Example of a neural network"""
import torch
import torch.nn as nn

torch.manual_seed(42)

print("\n1. BASIC ARTIFICIAL NEURON")

inputs = torch.tensor([[2.0, 3.0, 4.0]])
weights = torch.tensor([[0.5], [0.2], [0.1]])
bias = torch.tensor([1.0])

output = torch.matmul(inputs, weights) + bias

print("Inputs:", inputs)
print("Weighted sum with bias:", output)


print("\n2. ACTIVATION FUNCTIONS")

values = torch.tensor([-3.0, -1.0, 0.0, 1.0, 3.0])

relu = nn.ReLU()
sigmoid = nn.Sigmoid()
tanh = nn.Tanh()

print("Original:", values)
print("ReLU:", relu(values))
print("Sigmoid:", sigmoid(values))
print("Tanh:", tanh(values))


print("\n3. SINGLE LINEAR LAYER")

layer = nn.Linear(3, 5)

x = torch.tensor([[1.0, 2.0, 3.0]])
result = layer(x)

print("Input shape:", x.shape)
print("Output shape:", result.shape)
print("Output:", result)
print("Weights shape:", layer.weight.shape)
print("Bias shape:", layer.bias.shape)


print("\n4. MULTIPLE NEURONS")

layer = nn.Linear(4, 3)

x = torch.tensor([[1.0, 2.0, 3.0, 4.0]])
result = layer(x)

print("Input:", x)
print("Output:", result)
print("Output shape:", result.shape)


print("\n5. BUILDING A NEURAL NETWORK")

model = nn.Sequential(
    nn.Linear(3, 5),
    nn.ReLU(),
    nn.Linear(5, 2)
)

x = torch.tensor([[1.0, 2.0, 3.0]])
result = model(x)

print("Model:", model)
print("Prediction:", result)
print("Prediction shape:", result.shape)


print("\n6. UNDERSTANDING BATCH INPUT")

model = nn.Sequential(
    nn.Linear(3, 5),
    nn.ReLU(),
    nn.Linear(5, 2)
)

batch = torch.tensor([
    [1.0, 2.0, 3.0],
    [2.0, 3.0, 4.0],
    [3.0, 4.0, 5.0],
    [4.0, 5.0, 6.0]
])

result = model(batch)

print("Batch shape:", batch.shape)
print("Output shape:", result.shape)
print("Outputs:", result)


print("\n7. CUSTOM NEURAL NETWORK")

class SimpleNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer1 = nn.Linear(3, 5)
        self.activation = nn.ReLU()
        self.layer2 = nn.Linear(5, 2)

    def forward(self, x):
        x = self.layer1(x)
        x = self.activation(x)
        x = self.layer2(x)
        return x

custom_model = SimpleNetwork()

x = torch.tensor([[2.0, 4.0, 6.0]])
result = custom_model(x)

print("Custom model:", custom_model)
print("Output:", result)


print("\n8. EXERCISE 1: CREATE A LAYER")

exercise_layer = nn.Linear(4, 6)

exercise_input = torch.tensor([[1.0, 2.0, 3.0, 4.0]])
exercise_output = exercise_layer(exercise_input)

print("Exercise 1 output:", exercise_output)
print("Exercise 1 shape:", exercise_output.shape)


print("\n9. EXERCISE 2: BUILD A NETWORK")

exercise_model = nn.Sequential(
    nn.Linear(4, 8),
    nn.ReLU(),
    nn.Linear(8, 3)
)

exercise_input = torch.tensor([[1.0, 2.0, 3.0, 4.0]])
exercise_output = exercise_model(exercise_input)

print("Exercise 2 output:", exercise_output)
print("Exercise 2 shape:", exercise_output.shape)


print("\n10. EXERCISE 3: CHANGE THE BATCH SIZE")

exercise_batch = torch.randn(6, 4)
exercise_output = exercise_model(exercise_batch)

print("Batch input shape:", exercise_batch.shape)
print("Batch output shape:", exercise_output.shape)


print("\n11. EXERCISE 4: COUNT PARAMETERS")

parameter_model = nn.Sequential(
    nn.Linear(3, 5),
    nn.ReLU(),
    nn.Linear(5, 2)
)

total_parameters = sum(
    parameter.numel()
    for parameter in parameter_model.parameters()
)

print("Total trainable parameters:", total_parameters)

for name, parameter in parameter_model.named_parameters():
    print(name, parameter.shape, parameter.numel())


print("\n12. DAY 4 COMPLETE")
