import random, math

def roll_stats(samples=1000):
    rolls = [random.randint(1, 6) for _ in range(samples)]
    avg = sum(rolls) / len(rolls)
    return avg, min(rolls), max(rolls), math.isclose(avg, 3.5, rel_tol=0.2)

if __name__ == "__main__":
    print(roll_stats())
