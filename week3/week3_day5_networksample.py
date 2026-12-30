
import torch
import torch.nn as nn

torch.manual_seed(42)

print("\n1. CREATING THE DATASET")

X = torch.tensor([
    [2.0, 50.0, 40.0],
    [5.0, 80.0, 75.0],
    [1.0, 30.0, 25.0],
    [7.0, 90.0, 85.0],
    [3.0, 60.0, 55.0],
    [6.0, 85.0, 80.0],
    [2.0, 40.0, 35.0],
    [8.0, 95.0, 90.0]
])

y = torch.tensor([0, 1, 0, 1, 0, 1, 0, 1])

print("Input data:")
print(X)
print("Labels:")
print(y)
print("Input shape:", X.shape)
print("Label shape:", y.shape)


print("\n2. BUILDING THE NEURAL NETWORK")

model = nn.Sequential(
    nn.Linear(3, 8),
    nn.ReLU(),
    nn.Linear(8, 2)
)

print(model)


print("\n3. UNDERSTANDING MODEL PARAMETERS")

for name, parameter in model.named_parameters():
    print(name)
    print("Shape:", parameter.shape)
    print("Values:")
    print(parameter)

total_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
)

print("Total parameters:", total_parameters)


print("\n4. FORWARD PROPAGATION")

outputs = model(X)

print("Raw outputs:")
print(outputs)

print("Output shape:", outputs.shape)


print("\n5. CONVERTING OUTPUTS INTO PROBABILITIES")

probabilities = torch.softmax(outputs, dim=1)

print("Probabilities:")
print(probabilities)

print("Probability sums:")
print(probabilities.sum(dim=1))


print("\n6. MAKING PREDICTIONS")

predictions = torch.argmax(outputs, dim=1)

print("Predictions:", predictions)
print("Actual labels:", y)

accuracy = (predictions == y).float().mean()

print("Initial accuracy:", accuracy.item() * 100, "%")


print("\n7. CALCULATING LOSS")

loss_function = nn.CrossEntropyLoss()

loss = loss_function(outputs, y)

print("Initial loss:", loss.item())


print("\n8. UNDERSTANDING INDIVIDUAL LAYERS")

first_layer = model[0]
second_layer = model[2]

print("First layer input features:", first_layer.in_features)
print("First layer output features:", first_layer.out_features)
print("Second layer input features:", second_layer.in_features)
print("Second layer output features:", second_layer.out_features)


print("\n9. PREDICTING ONE EXAMPLE")

single_input = torch.tensor([[4.0, 70.0, 65.0]])

single_output = model(single_input)
single_probabilities = torch.softmax(single_output, dim=1)
single_prediction = torch.argmax(single_output, dim=1)

print("Input:", single_input)
print("Raw output:", single_output)
print("Probabilities:", single_probabilities)
print("Predicted class:", single_prediction.item())


print("\n10. EXERCISE 1: BUILD YOUR OWN NETWORK")

exercise_model = nn.Sequential(
    nn.Linear(4, 10),
    nn.ReLU(),
    nn.Linear(10, 3)
)

exercise_input = torch.randn(5, 4)
exercise_output = exercise_model(exercise_input)

print("Exercise input shape:", exercise_input.shape)
print("Exercise output shape:", exercise_output.shape)


print("\n11. EXERCISE 2: CHANGE THE HIDDEN LAYER")

second_model = nn.Sequential(
    nn.Linear(3, 12),
    nn.ReLU(),
    nn.Linear(12, 2)
)

second_output = second_model(X)

print("Second model output shape:", second_output.shape)


print("\n12. EXERCISE 3: COMPARE PREDICTIONS WITH LABELS")

second_predictions = torch.argmax(second_output, dim=1)

print("Predictions:", second_predictions)
print("Actual labels:", y)

correct_predictions = (second_predictions == y).sum()

print("Correct predictions:", correct_predictions.item())
print("Total examples:", len(y))


print("\n13. EXERCISE 4: CALCULATE A NEW LOSS")

second_loss = loss_function(second_output, y)

print("Second model loss:", second_loss.item())


print("\n14. DAY 5 COMPLETE")
