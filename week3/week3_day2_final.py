
import torch

print("\n========== 1. RESHAPING ==========")

a = torch.arange(1, 25)

print("Original tensor:", a)
print("Shape:", a.shape)

matrix = a.reshape(4, 6)

print("Reshaped 4x6:\n", matrix)
print("Reshaped 3x8:\n", a.reshape(3, 8))
print("Automatic reshape:\n", a.reshape(4, -1))

print("\n========== 2. TRANSPOSE ==========")

print("Original matrix:\n", matrix)
print("Transposed matrix:\n", matrix.T)
print("Original shape:", matrix.shape)
print("Transposed shape:", matrix.T.shape)

print("\n========== 3. UNSQUEEZE AND SQUEEZE ==========")

b = torch.tensor([10, 20, 30])

print("Original:", b)
print("Original shape:", b.shape)

expanded_0 = b.unsqueeze(0)
expanded_1 = b.unsqueeze(1)

print("Unsqueeze 0:\n", expanded_0)
print("Shape:", expanded_0.shape)

print("Unsqueeze 1:\n", expanded_1)
print("Shape:", expanded_1.shape)

print("Squeeze:\n", expanded_0.squeeze())
print("Shape:", expanded_0.squeeze().shape)

print("\n========== 4. CONCATENATION AND STACKING ==========")

c = torch.tensor([1, 2, 3])
d = torch.tensor([4, 5, 6])

print("Concatenation:")
print(torch.cat((c, d), dim=0))

print("Stacking dimension 0:")
print(torch.stack((c, d), dim=0))

print("Stacking dimension 1:")
print(torch.stack((c, d), dim=1))

print("\n========== 5. BROADCASTING ==========")

e = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])

f = torch.tensor([10, 20, 30])

print("Matrix:\n", e)
print("Vector:", f)
print("Matrix + vector:\n", e + f)

g = torch.tensor([
    [100],
    [200]
])

print("Matrix + column:\n", e + g)

print("\n========== 6. MATRIX MULTIPLICATION ==========")

x = torch.randn(3, 4)
y = torch.randn(4, 2)

result = torch.matmul(x, y)

print("X shape:", x.shape)
print("Y shape:", y.shape)
print("Result:\n", result)
print("Result shape:", result.shape)

print("\n========== 7. PRACTICAL EXERCISE 1 ==========")

p = torch.arange(1, 13)

print("Original tensor:", p)

p = p.reshape(3, 4)

print("Reshaped tensor:\n", p)
print("Transposed tensor:\n", p.T)

print("\n========== 8. PRACTICAL EXERCISE 2 ==========")

q = torch.tensor([
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18]
])

print("Matrix:\n", q)
print("Row sums:", torch.sum(q, dim=1))
print("Column sums:", torch.sum(q, dim=0))
print("Overall mean:", torch.mean(q.float()))

print("\n========== 9. PRACTICAL EXERCISE 3 ==========")

r = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])

s = torch.tensor([10, 20, 30])

print("Broadcasting result:\n", r + s)

print("\n========== 10. PRACTICAL EXERCISE 4 ==========")

m1 = torch.randn(3, 4)
m2 = torch.randn(4, 2)

final_result = torch.matmul(m1, m2)

print("First matrix shape:", m1.shape)
print("Second matrix shape:", m2.shape)
print("Final result shape:", final_result.shape)

print("\n========== DAY 2 COMPLETED ==========")
