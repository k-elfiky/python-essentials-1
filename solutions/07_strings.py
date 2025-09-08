def is_anagram(a: str, b: str) -> bool:
    import string
    to_letters = lambda s: sorted(ch.lower() for ch in s if ch in string.ascii_letters)
    return to_letters(a) == to_letters(b)

def char_freq(s: str) -> dict[str, int]:
    d = {}
    for ch in s:
        d[ch] = d.get(ch, 0) + 1
    return d

def title_case(s: str) -> str:
    parts = s.split()
    return " ".join(p[0].upper() + p[1:].lower() if p else "" for p in parts)
