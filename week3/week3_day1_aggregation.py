
import torch

a = torch.tensor([10.0, 20.0, 30.0, 40.0, 50.0])

print("Sum:", torch.sum(a))
print("Mean:", torch.mean(a))
print("Maximum:", torch.max(a))
print("Minimum:", torch.min(a))
print("Standard deviation:", torch.std(a))
print("Number of elements:", a.numel())

matrix = torch.tensor([
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0]
])

print("\nColumn sums:", torch.sum(matrix, dim=0))
print("Row sums:", torch.sum(matrix, dim=1))
print("Column means:", torch.mean(matrix, dim=0))
print("Row means:", torch.mean(matrix, dim=1))
