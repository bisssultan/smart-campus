# Smart Campus Room Availability Checker

A small Python project that checks whether a campus room can be booked.
Used for **AI-Driven Software Engineering, Practice #13** (team workflow: Git, issues, pull requests, code review).

All rooms and bookings are **fictional**. No secrets or real data are stored in this repository.

## Acceptance criteria

| ID  | Rule |
|-----|------|
| AC1 | Start time is in the future. |
| AC2 | Duration is > 0 and ≤ 120 minutes. |
| AC3 | Overlapping bookings are unavailable (adjacent intervals are allowed). |
| AC4 | Blocked room is unavailable. |
| AC5 | Result is clear; bookings remain unchanged. |
| AC6 | Invalid inputs show understandable feedback. |

## Project structure

```
smart_campus/checker.py   # availability logic
smart_campus/data.py      # fictional rooms and bookings
main.py                   # command-line demo
tests/test_checker.py     # unit tests
```

## Setup

Requires **Python 3.9+**. No extra packages needed.

```bash
git clone https://github.com/<owner>/smart-campus.git
cd smart-campus
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run the demo

```bash
python main.py A102 2030-01-15T09:00 60
python main.py A101 2030-01-15T11:00 121
```

## Team workflow

1. Create an issue first.
2. Work on a branch (`fix/...`, `test/...`), never push directly to `main`.
3. Open a pull request linked to the issue.
4. A teammate reviews; the author does not self-approve.
5. Merge only after approval and passing tests.
