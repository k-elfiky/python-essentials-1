from src.07_strings.palindrome import is_palindrome

def test_is_palindrome():
    assert is_palindrome("Never odd or even")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("Hello, world")
