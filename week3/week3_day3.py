
import torch

print("\n1. BASIC AUTOGRAD")

x = torch.tensor(3.0, requires_grad=True)
y = x ** 2

y.backward()

print("Input:", x.item())
print("Output:", y.item())
print("Gradient:", x.grad.item())

print("\n2. GRADIENTS AND COMPUTATIONAL GRAPHS")

x = torch.tensor(2.0, requires_grad=True)
a = x ** 2
b = 3 * x
y = a + b

y.backward()

print("a:", a.item())
print("b:", b.item())
print("y:", y.item())
print("Gradient:", x.grad.item())

print("\n3. MULTIPLE VARIABLES")

x = torch.tensor(2.0, requires_grad=True)
z = torch.tensor(3.0, requires_grad=True)

y = x ** 2 + z ** 2

y.backward()

print("Output:", y.item())
print("Gradient x:", x.grad.item())
print("Gradient z:", z.grad.item())

print("\n4. CHAIN RULE")

x = torch.tensor(2.0, requires_grad=True)
y = (x ** 2 + 1) ** 3

y.backward()

print("Output:", y.item())
print("Gradient:", x.grad.item())

print("\n5. TENSOR GRADIENTS")

x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
y = x ** 2
loss = y.sum()

loss.backward()

print("Input:", x)
print("Output:", y)
print("Loss:", loss.item())
print("Gradients:", x.grad)

print("\n6. GRADIENT ACCUMULATION")

w = torch.tensor(2.0, requires_grad=True)

loss1 = w ** 2
loss1.backward()

print("First gradient:", w.grad.item())

loss2 = w ** 2
loss2.backward()

print("Accumulated gradient:", w.grad.item())

w.grad.zero_()

loss3 = w ** 2
loss3.backward()

print("Gradient after reset:", w.grad.item())

print("\n7. DETACH")

x = torch.tensor(5.0, requires_grad=True)
y = x ** 2
z = y.detach()

print("Original output:", y.item())
print("Detached output:", z.item())
print("Requires gradients:", z.requires_grad)

print("\n8. NO GRADIENT CALCULATION")

x = torch.tensor(4.0, requires_grad=True)

with torch.no_grad():
    y = x ** 2

print("Output:", y.item())
print("Requires gradients:", y.requires_grad)

print("\n9. EXERCISE 1: DERIVATIVE")

x = torch.tensor(4.0, requires_grad=True)
y = x ** 3 + 2 * x ** 2 + 5 * x

y.backward()

print("Output:", y.item())
print("Gradient:", x.grad.item())

print("\n10. EXERCISE 2: MULTIPLE VARIABLES")

a = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(4.0, requires_grad=True)

y = a ** 2 + 2 * b ** 2 + a * b

y.backward()

print("Output:", y.item())
print("Gradient a:", a.grad.item())
print("Gradient b:", b.grad.item())

print("\n11. EXERCISE 3: GRADIENT DESCENT")

weight = torch.tensor(5.0, requires_grad=True)
target = torch.tensor(2.0)
learning_rate = 0.1

prediction = weight
loss = (prediction - target) ** 2

loss.backward()

print("Weight before update:", weight.item())
print("Loss:", loss.item())
print("Gradient:", weight.grad.item())

with torch.no_grad():
    weight -= learning_rate * weight.grad

print("Weight after update:", weight.item())

print("\n12. EXERCISE 4: MANUAL GRADIENT CHECK")

x = torch.tensor(5.0, requires_grad=True)
y = 3 * x ** 2 + 4 * x + 2

y.backward()

print("Output:", y.item())
print("PyTorch gradient:", x.grad.item())
print("Expected gradient:", 6 * 5 + 4)

print("\nWEEK 3 DAY 3 COMPLETE")
