"""Complete definitions for all 6 canonical Python handbook mini-projects."""

MINI_PROJECT_CONTENT: dict[str, dict] = {
    "mp-student-marks-manager": {
        "starter_code": '''"""Mini-Project 1: Student marks manager.

Use lists and dictionaries to store students, calculate averages,
update records, and display sorted results.
"""


class StudentMarksManager:
    def __init__(self) -> None:
        self.records: dict[str, list[float]] = {}

    def add_student(self, name: str, marks: list[float] | None = None) -> None:
        # TODO: Validate non-empty name and store a copy of marks
        pass

    def add_mark(self, name: str, mark: float) -> None:
        # TODO: Ensure student exists and mark is in 0..100
        pass

    def average(self, name: str) -> float:
        # TODO: Return arithmetic mean (raise ValueError if no marks)
        pass

    def leaderboard(self) -> list[tuple[str, float]]:
        # TODO: Return (name, avg) sorted highest average first
        pass


if __name__ == "__main__":
    mgr = StudentMarksManager()
    # Add sample students and print mgr.leaderboard()
''',
        "reference_solution": '''def build_marks_manager():
    records: dict[str, list[float]] = {}

    def add_student(name: str, marks: list[float] | None = None) -> None:
        clean = name.strip()
        if not clean:
            raise ValueError("Name cannot be empty")
        records[clean] = list(marks) if marks is not None else []

    def add_mark(name: str, mark: float) -> None:
        if name not in records:
            raise KeyError(f"Unknown student: {name}")
        if not (0 <= mark <= 100):
            raise ValueError("Mark must be between 0 and 100")
        records[name].append(float(mark))

    def average(name: str) -> float:
        marks = records[name]
        if not marks:
            raise ValueError(f"No marks recorded for {name}")
        return sum(marks) / len(marks)

    def leaderboard() -> list[tuple[str, float]]:
        scored = [(n, round(average(n), 2)) for n in records if records[n]]
        return sorted(scored, key=lambda item: (-item[1], item[0]))

    return add_student, add_mark, average, leaderboard
''',
    },
    "mp-expense-tracker": {
        "starter_code": '''"""Mini-Project 2: Expense tracker.

Use functions, input validation, lists/dictionaries, and JSON file storage.
Add categories and monthly totals.
"""

import json
from collections import defaultdict
from pathlib import Path


def add_expense(expenses: list[dict], amount: float, category: str, month: str) -> None:
    # TODO: Validate amount > 0, non-empty category, YYYY-MM month
    pass


def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    # TODO: Sum amounts per category using defaultdict(float)
    pass


def totals_by_month(expenses: list[dict]) -> dict[str, float]:
    # TODO: Sum amounts per YYYY-MM month
    pass


def save_expenses(expenses: list[dict], path: Path) -> None:
    # TODO: Write JSON cleanly with UTF-8 encoding
    pass


def load_expenses(path: Path) -> list[dict]:
    # TODO: Load JSON if exists, otherwise return []
    pass
''',
        "reference_solution": '''import json
from collections import defaultdict
from pathlib import Path


def add_expense(expenses: list[dict], amount: float, category: str, month: str) -> None:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    clean_cat = category.strip()
    if not clean_cat:
        raise ValueError("Category cannot be empty")
    expenses.append({"amount": round(float(amount), 2), "category": clean_cat, "month": month})


def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += item["amount"]
    return {k: round(v, 2) for k, v in totals.items()}


def totals_by_month(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for item in expenses:
        totals[item["month"]] += item["amount"]
    return {k: round(v, 2) for k, v in sorted(totals.items())}


def save_expenses(expenses: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(expenses, fh, indent=2)


def load_expenses(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)
''',
    },
    "mp-bank-account-model": {
        "starter_code": '''"""Mini-Project 3: Bank account model.

Use classes, instance state, properties, methods, and custom exceptions
for invalid deposits or withdrawals.
"""


class InvalidAmountError(Exception):
    """Raised when a deposit or withdrawal amount is non-positive."""


class InsufficientFundsError(Exception):
    """Raised when withdrawal exceeds the available balance."""


class BankAccount:
    def __init__(self, owner: str, opening_balance: float = 0.0) -> None:
        # TODO: Validate opening_balance >= 0 and store transaction history
        pass

    @property
    def balance(self) -> float:
        # TODO: Return read-only balance
        pass

    def deposit(self, amount: float) -> float:
        # TODO: Validate and append transaction
        pass

    def withdraw(self, amount: float) -> float:
        # TODO: Validate positive amount and sufficient funds
        pass
''',
        "reference_solution": '''class InvalidAmountError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


class BankAccount:
    def __init__(self, owner: str, opening_balance: float = 0.0) -> None:
        if opening_balance < 0:
            raise InvalidAmountError("Opening balance cannot be negative")
        self.owner = owner
        self._balance = float(opening_balance)
        self.history: list[tuple[str, float]] = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError("Deposit must be positive")
        self._balance += float(amount)
        self.history.append(("deposit", float(amount)))
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountError("Withdrawal must be positive")
        if amount > self._balance:
            raise InsufficientFundsError("Insufficient funds")
        self._balance -= float(amount)
        self.history.append(("withdraw", float(amount)))
        return self._balance

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance:.2f})"
''',
    },
    "mp-text-analyser": {
        "starter_code": '''"""Mini-Project 4: Text analyser.

Normalise text with string methods, count words and characters with Counter,
and return/save a structured JSON summary.
"""

import string
from collections import Counter


def analyse_text(text: str) -> dict:
    # TODO:
    # 1. Casefold and strip punctuation
    # 2. Split into words and count with Counter
    # 3. Count non-whitespace characters with Counter
    # 4. Return summary dict (word_count, unique_words, top_words, top_chars)
    pass
''',
        "reference_solution": '''import string
from collections import Counter


def analyse_text(text: str) -> dict:
    normalized = text.casefold().translate(str.maketrans("", "", string.punctuation))
    words = normalized.split()
    word_counts = Counter(words)
    char_counts = Counter(ch for ch in normalized if not ch.isspace())
    return {
        "word_count": len(words),
        "unique_words": len(word_counts),
        "top_words": word_counts.most_common(5),
        "top_chars": char_counts.most_common(5),
    }
''',
    },
    "mp-iterator-generator-practice": {
        "starter_code": '''"""Mini-Project 5: Iterator and generator practice.

Write a custom iterator and a generator that yields a sequence lazily.
Compare memory and exhaustion behaviour against a list.
"""

import sys


class RangeStepIterator:
    def __init__(self, start: int, stop: int, step: int = 1) -> None:
        # TODO: Store state
        pass

    def __iter__(self):
        return self

    def __next__(self) -> int:
        # TODO: Yield next value or raise StopIteration
        pass


def range_step_gen(start: int, stop: int, step: int = 1):
    # TODO: Yield lazily with `yield`
    pass
''',
        "reference_solution": '''class RangeStepIterator:
    def __init__(self, start: int, stop: int, step: int = 1) -> None:
        if step <= 0:
            raise ValueError("step must be positive")
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.current >= self.stop:
            raise StopIteration
        val = self.current
        self.current += self.step
        return val


def range_step_gen(start: int, stop: int, step: int = 1):
    if step <= 0:
        raise ValueError("step must be positive")
    current = start
    while current < stop:
        yield current
        current += step
''',
    },
    "mp-testable-utility-package": {
        "starter_code": '''"""Mini-Project 6: Small testable utility package.

Split helper functions into modules, write unittest tests, add type hints,
and isolate dependencies using a virtual environment.
"""

import unittest


def normalize_slug(text: str) -> str:
    # TODO: Convert 'Hello, World!' -> 'hello-world'
    pass


def chunk_list(items: list[int], size: int) -> list[list[int]]:
    # TODO: Split list into chunks of `size` (raise ValueError if size <= 0)
    pass


class TestUtils(unittest.TestCase):
    # TODO: Add happy-path and edge-case tests
    pass
''',
        "reference_solution": '''import string
import unittest


def normalize_slug(text: str) -> str:
    cleaned = text.strip().casefold().translate(str.maketrans("", "", string.punctuation))
    return "-".join(cleaned.split())


def chunk_list(items: list[int], size: int) -> list[list[int]]:
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(0, len(items), size)]


class TestUtils(unittest.TestCase):
    def test_slug(self) -> None:
        self.assertEqual(normalize_slug("  Hello, World! "), "hello-world")

    def test_chunk_list(self) -> None:
        self.assertEqual(chunk_list([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_chunk_invalid_size(self) -> None:
        with self.assertRaises(ValueError):
            chunk_list([1, 2], 0)
''',
    },
}
