from src.08_functions.factorial import factorial

def test_factorial_small():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
