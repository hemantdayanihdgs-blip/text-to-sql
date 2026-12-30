
import torch

a = torch.tensor([10, 20, 30, 40, 50, 60])

print("First element:", a[0])
print("Last element:", a[-1])
print("Elements from index 1 to 3:", a[1:4])
print("First three elements:", a[:3])
print("Every second element:", a[::2])

matrix = torch.tensor([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\nFirst row:", matrix[0])
print("Second column:", matrix[:, 1])
print("Element at row 2, column 3:", matrix[1, 2])
print("First two rows:\n", matrix[:2, :])
