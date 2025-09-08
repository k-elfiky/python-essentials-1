def factorial_iter(n: int) -> int:
    if n < 0: raise ValueError("n >= 0")
    out = 1
    for i in range(2, n+1):
        out *= i
    return out

def fib(n: int) -> int:
    if n < 0: raise ValueError("n >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def apply(func, iterable):
    return [func(x) for x in iterable]
