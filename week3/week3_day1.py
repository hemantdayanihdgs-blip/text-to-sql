
import torch

scalar = torch.tensor(10)

vector = torch.tensor([10, 20, 30, 40])

matrix = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])

tensor_3d = torch.tensor([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("Scalar:", scalar)
print("Vector:", vector)
print("Matrix:", matrix)
print("3D Tensor:", tensor_3d)

print("\nTensor Properties")

for name, value in [
    ("Scalar", scalar),
    ("Vector", vector),
    ("Matrix", matrix),
    ("3D Tensor", tensor_3d)
]:
    print(name)
    print("Shape:", value.shape)
    print("Dimensions:", value.ndim)
    print("Data type:", value.dtype)
    print()
