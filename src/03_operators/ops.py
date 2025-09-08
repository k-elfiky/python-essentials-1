def precedence_demo():
    return 2 + 3 * 4  # 14, not 20

def bitwise_demo(x, y):
    return {
        "and": x & y,
        "or": x | y,
        "xor": x ^ y,
        "shift_left": x << 1,
        "shift_right": x >> 1,
    }
