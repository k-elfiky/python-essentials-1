def grade(score: float) -> str:
    if not 0 <= score <= 100:
        raise ValueError("score must be in 0..100")
    if score >= 90: return "A"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    elif score >= 60: return "D"
    else: return "F"

def max3(a,b,c):
    m = a
    if b > m: m = b
    if c > m: m = c
    return m
