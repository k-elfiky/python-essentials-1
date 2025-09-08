def c_to_f(c): return c * 9/5 + 32
def f_to_c(f): return (f - 32) * 5/9

def age(birth_year, current_year):
    if birth_year > current_year:
        raise ValueError("Birth year in future")
    return current_year - birth_year

print(c_to_f(0), f_to_c(32))
print(age(2000, 2025))
print(f"Hello {{name}}! Your favorite number is {{3.14159:.3f}}.")
