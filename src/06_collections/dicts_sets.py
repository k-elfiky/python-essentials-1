def invert_dict(d: dict) -> dict:
    return {v: k for k, v in d.items()}

def unique_words(text: str) -> set[str]:
    words = [w.strip(".,!?").lower() for w in text.split()]
    return set(w for w in words if w)

if __name__ == "__main__":
    sample = {"us":"United States","eg":"Egypt","de":"Germany"}
    print(invert_dict(sample))
    print(unique_words("Hello hello, Cairo! Hello Egypt."))
