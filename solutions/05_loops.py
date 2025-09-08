def fizzbuzz_while(n):
    i = 1
    out = []
    while i <= n:
        s = ""
        if i % 3 == 0: s += "Fizz"
        if i % 5 == 0: s += "Buzz"
        out.append(s or str(i))
        i += 1
    return out

def sum_evens():
    total = 0
    for x in range(2, 101, 2):
        total += x
    return total

def count_sign(nums):
    pos = neg = zero = 0
    for x in nums:
        if x > 0: pos += 1
        elif x < 0: neg += 1
        else: zero += 1
    return pos, neg, zero
