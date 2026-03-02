# Agni Project Submission Repository

This repository is now set up so you can submit the repo link directly.

## What's included

- A clean Python project layout.
- A working example solution module (`src/agni/solution.py`).
- Unit tests (`tests/test_solution.py`).
- Simple run instructions for local validation.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

## Run the solution

```bash
python -m src.agni.solution
```

The script reads numbers from standard input and prints:

- count
- sum
- minimum
- maximum
- average

### Example

Input:

```text
10 20 30 40
```

Output:

```text
count=4
sum=100
min=10
max=40
avg=25.00
```

## Customize for your assignment

If your assignment has a specific prompt, replace the logic inside `src/agni/solution.py` and update tests in `tests/test_solution.py`.

## Submission checklist

- [x] Code present in repository
- [x] Tests included
- [x] README with setup and run steps
- [x] Commands verified locally
