import torch

a = torch.tensor([[1, 2], [3, 4]])
b = torch.tensor([[5, 6], [7, 8]])

e = torch.tensor([1, 2, 3, 4, 5, 6])

print(e.reshape(2, 3))
print(e.reshape(3, 2))
print(e.reshape(6, 1))
d = torch.tensor([10, 20, 30, 40, 50])

print(d[0])
print(d[2])
print(d[-1])
print(d[1:4])

print("Addition:")
print(a + b)

print("Element-wise multiplication:")
print(a * b)

print("Matrix multiplication:")
print(torch.matmul(a, b))