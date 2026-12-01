def fibonacci_rabbits(n, k):
    f1, f2 = 1, 1
    for _ in range(n - 2):
        f1, f2 = f2, f2 + k * f1
    return f2

n, k = 5, 3

print(fibonacci_rabbits(n, k))
