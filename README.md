# Python Essentials 1 — Study Repo (Cisco NetAcad)

A complete, hands-on repository aligned to **Cisco Networking Academy: Python Essentials 1**.
Use it as a self-study companion or a base for teaching. It includes concise lesson notes,
runnable examples, exercises (with solutions), and tests.

## What’s inside

```
python-essentials-1-repo/
├─ README.md
├─ LICENSE
├─ .gitignore
├─ pyproject.toml
├─ requirements.txt
├─ lessons/                # Concise notes aligned to course modules
├─ src/                    # Runnable example scripts
├─ exercises/              # Practice problems per lesson
├─ solutions/              # Reference solutions
└─ tests/                  # Pytest-based checks for selected exercises
```

## Course mapping (PE1 → repo)

- **Module 1: Getting Started** → `lessons/01_getting_started.md`, `src/01_basics/`
- **Module 2: Data Types, Variables, Basic I/O** → `lessons/02_data_types.md`, `src/02_data/`
- **Module 3: Operators and Expressions** → `lessons/03_operators.md`, `src/03_operators/`
- **Module 4: Control Flow (if/elif/else)** → `lessons/04_control_flow.md`, `src/04_control_flow/`
- **Module 5: Loops (while/for), Ranges** → `lessons/05_loops.md`, `src/05_loops/`
- **Module 6: Collections (lists, tuples, dicts, sets)** → `lessons/06_collections.md`, `src/06_collections/`
- **Module 7: Strings & Built-ins** → `lessons/07_strings.md`, `src/07_strings/`
- **Module 8: Functions** → `lessons/08_functions.md`, `src/08_functions/`
- **Module 9: Errors & Exceptions** → `lessons/09_exceptions.md`, `src/09_exceptions/`
- **Module 10: Modules & Packages** → `lessons/10_modules_packages.md`, `src/10_modules_packages/`

> Note: Some academies merge/split modules differently. This mapping keeps the fundamentals that PE1 covers.

## Quick start

1. **Run examples**
   ```bash
   python -m src.01_basics.hello
   python -m src.05_loops.fizzbuzz
   ```
2. **Do exercises** (in `exercises/`) and compare with `solutions/`.
3. **Run tests**
   ```bash
   python -m pip install -r requirements.txt
   pytest -q
   ```

## Contributing / Using in a class
- Fork this repo and assign exercises per lesson.
- Hide `solutions/` for learners or use branches.
- Expand `tests/` with your own checks.

---

© 2025 Your Name. Licensed under MIT (see `LICENSE`).
