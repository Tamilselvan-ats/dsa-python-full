"""Canonical Python Handbook Lessons — Part 4: Chapters 13 to 15 (Complete Stdlib Toolkit)."""

from __future__ import annotations

from app.content.python.part1_foundations import _unit

CHAPTERS_13_TO_15: dict[str, list[dict]] = {
    "py-ch13-iterators-generators": [
        _unit(
            title="13.1 Iterable versus iterator",
            summary="Distinguish reusable **iterables** (`iter(obj)`) from stateful one-pass **iterators** (`next(it)`, `StopIteration`).",
            why_it_exists="Explains how `for` loops work under the hood across lists, files, sets, ranges, and generators.",
            concept_paragraphs=[
                "An **iterable** can be looped over repeatedly (`list`, `str`, `tuple`, `dict`, `set`, `range`) and produces an iterator via `iter(obj)`.",
                "An **iterator** tracks its current position, yields the next element on `next(iterator)`, and raises `StopIteration` when exhausted.",
            ],
            analogy="A book is an iterable; a bookmark moving page by page through the book is an iterator.",
            syntax_variations=[
                {"label": "Manual iteration", "code": "it = iter(['Asha', 'Bala', 'Chen'])\nnext(it)  # 'Asha'\nnext(it)  # 'Bala'\nnext(it)  # 'Chen'"},
            ],
            demos=[
                {
                    "title": "Advancing an iterator until StopIteration",
                    "code": "names = [\"Asha\", \"Bala\", \"Chen\"]\nit = iter(names)\nprint(next(it), next(it), next(it))\ntry:\n    print(next(it))\nexcept StopIteration:\n    print(\"Exhausted!\")",
                    "expected_output": "Asha Bala Chen\nExhausted!",
                    "line_by_line": [{"line": "next(it)", "explanation": "Consumes one element and advances internal cursor."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch13-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Use `iter()` and `next(it, 'END')` with a default fallback on `[10, 20]`.",
                    "starter_code": "nums = [10, 20]\n",
                    "hints": ["Call `next(it, 'END')` three times."],
                    "solution": "it = iter([10, 20])\nprint(next(it, 'END'), next(it, 'END'), next(it, 'END'))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch13-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Verify that `iter(it) is it` for an iterator, whereas `iter(lst) is not lst` for a list.",
                    "starter_code": "lst = [1, 2]\nit = iter(lst)\n",
                    "test_hint": "Compare identities using `is`.",
                    "solution": "lst = [1, 2]\nit = iter(lst)\nprint(iter(it) is it, iter(lst) is lst)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch13-t01-q1",
                    "type": "output",
                    "prompt": "What exception does `next()` raise when an iterator has no more items?",
                    "options": ["IndexError", "EndError", "StopIteration", "KeyError"],
                    "answer_index": 2,
                    "explanation": "Iterators signal exhaustion by raising `StopIteration`.",
                }
            ],
        ),
        _unit(
            title="13.2 The iterator protocol",
            summary="Build custom iterator classes implementing `__iter__` (returning `self`) and `__next__` (raising `StopIteration`).",
            why_it_exists="Gives full control over stateful custom sequences and streaming pipelines.",
            concept_paragraphs=[
                "Any object defining both `__iter__(self)` returning `self` and `__next__(self)` returning the next value (or raising `StopIteration`) satisfies Python's iterator protocol.",
            ],
            analogy="A custom counter clicker with a hard limit — each click yields the next ticket until it runs out.",
            syntax_variations=[
                {"label": "CountUpTo Iterator", "code": "class CountUpTo:\n    def __init__(self, limit): self.current, self.limit = 1, limit\n    def __iter__(self): return self\n    def __next__(self):\n        if self.current > self.limit: raise StopIteration\n        v = self.current; self.current += 1; return v"},
            ],
            demos=[
                {
                    "title": "Running CountUpTo(3)",
                    "code": "class CountUpTo:\n    def __init__(self, limit):\n        self.current = 1\n        self.limit = limit\n    def __iter__(self):\n        return self\n    def __next__(self):\n        if self.current > self.limit:\n            raise StopIteration\n        value = self.current\n        self.current += 1\n        return value\n\nfor n in CountUpTo(3):\n    print(n)",
                    "expected_output": "1\n2\n3",
                    "line_by_line": [{"line": "raise StopIteration", "explanation": "Cleanly tells the `for` loop to stop."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch13-t02-g1",
                    "difficulty": "medium",
                    "prompt": "Write an iterator `EvenUpTo(limit)` yielding even numbers `2, 4, ... <= limit`.",
                    "starter_code": "class EvenUpTo:\n    pass\n",
                    "hints": ["Start `self.current = 2` and step by `+= 2`."],
                    "solution": "class EvenUpTo:\n    def __init__(self, limit): self.cur, self.limit = 2, limit\n    def __iter__(self): return self\n    def __next__(self):\n        if self.cur > self.limit: raise StopIteration\n        v = self.cur; self.cur += 2; return v\nprint(list(EvenUpTo(8)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch13-t02-i1",
                    "difficulty": "medium",
                    "prompt": "Write a countdown iterator `CountDown(start)` yielding `start, ..., 1`.",
                    "starter_code": "class CountDown:\n    pass\n",
                    "test_hint": "Stop when `self.cur < 1`.",
                    "solution": "class CountDown:\n    def __init__(self, start): self.cur = start\n    def __iter__(self): return self\n    def __next__(self):\n        if self.cur < 1: raise StopIteration\n        v = self.cur; self.cur -= 1; return v\nprint(list(CountDown(3)))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch13-t02-q1",
                    "type": "concept",
                    "prompt": "Which two dunder methods make an object satisfy the iterator protocol?",
                    "options": ["__start__ and __end__", "__iter__ and __next__", "__get__ and __set__", "__enter__ and __exit__"],
                    "answer_index": 1,
                    "explanation": "An iterator implements `__iter__` and `__next__`.",
                }
            ],
        ),
        _unit(
            title="13.3 Generator functions and yield",
            summary="Replace verbose iterator boilerplate with crisp generator functions using `yield`.",
            why_it_exists="Pausing and resuming local state automatically makes lazy sequences dramatically shorter and easier to read.",
            concept_paragraphs=[
                "Calling a function containing `yield` returns a **generator object** without immediately running the body. Each `next()` runs until the next `yield`, pauses with locals preserved, and resumes on the subsequent `next()`.",
            ],
            analogy="A bookmarking chef who pauses after plating each dish and waits for the waiter to ask for the next dish.",
            syntax_variations=[
                {"label": "yield Generator", "code": "def count_up_to(limit):\n    current = 1\n    while current <= limit:\n        yield current\n        current += 1"},
            ],
            demos=[
                {
                    "title": "count_up_to generator",
                    "code": "def count_up_to(limit):\n    current = 1\n    while current <= limit:\n        yield current\n        current += 1\n\ng = count_up_to(3)\nprint(list(g))\nprint(\"after exhaustion:\", list(g))",
                    "expected_output": "[1, 2, 3]\nafter exhaustion: []",
                    "line_by_line": [{"line": "yield current", "explanation": "Emits `current` and suspends frame state until the next request."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch13-t03-g1",
                    "difficulty": "medium",
                    "prompt": "Write a generator `fibonacci(n)` yielding the first `n` Fibonacci numbers.",
                    "starter_code": "def fibonacci(n):\n    pass\n",
                    "hints": ["Track `a, b = 0, 1`, loop `n` times, `yield a`, then `a, b = b, a + b`."],
                    "solution": "def fibonacci(n):\n    a, b = 0, 1\n    for _ in range(n):\n        yield a\n        a, b = b, a + b\nprint(list(fibonacci(7)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch13-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Write a generator `squares_up_to(n)` yielding `1, 4, 9, ... <= n`.",
                    "starter_code": "def squares_up_to(n):\n    pass\n",
                    "test_hint": "Loop while `k * k <= n`.",
                    "solution": "def squares_up_to(n):\n    k = 1\n    while k * k <= n:\n        yield k * k\n        k += 1\nprint(list(squares_up_to(25)))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch13-t03-q1",
                    "type": "concept",
                    "prompt": "What does calling a generator function (containing `yield`) immediately return?",
                    "options": ["The first yielded value", "A list of all values", "A generator object (lazy iterator)", "None"],
                    "answer_index": 2,
                    "explanation": "Calling a generator function returns a generator object ready to be iterated.",
                }
            ],
        ),
        _unit(
            title="13.4 Lazy evaluation",
            summary="Compare eager list allocation against constant-memory lazy generation — and remember one-pass exhaustion.",
            why_it_exists="Processing large streams without blowing memory limits is a real-world engineering superpower.",
            concept_paragraphs=[
                "`[n * n for n in range(1_000_000)]` builds all 1M ints in RAM immediately (eager). `(n * n for n in range(1_000_000))` produces each value on demand (lazy).",
                "Remember: a generator is **one-pass**. Call the generator function again if you need a fresh pass.",
            ],
            analogy="Netflix streaming (lazy) vs downloading every movie on Earth before pressing play (eager).",
            syntax_variations=[
                {"label": "Eager vs Lazy", "code": "eager = [n * n for n in range(1_000_000)]\nlazy = (n * n for n in range(1_000_000))"},
            ],
            demos=[
                {
                    "title": "Memory size comparison via sys.getsizeof",
                    "code": "import sys\neager = [n * n for n in range(10000)]\nlazy = (n * n for n in range(10000))\nprint(\"list bytes:\", sys.getsizeof(eager))\nprint(\"gen bytes:\", sys.getsizeof(lazy))\nprint(\"first lazy value:\", next(lazy))",
                    "expected_output": "list bytes: ~85176\ngen bytes: ~200\nfirst lazy value: 0",
                    "line_by_line": [{"line": "sys.getsizeof(lazy)", "explanation": "Stays tiny and constant regardless of range size!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch13-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Find the first square greater than 500 lazily without building a list.",
                    "starter_code": "# use generator expression + next()\n",
                    "hints": ["`next(n * n for n in range(100) if n * n > 500)`."],
                    "solution": "print(next(n * n for n in range(100) if n * n > 500))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch13-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Demonstrate that calling a generator function twice creates two independent iterators.",
                    "starter_code": "def gen(): yield 1; yield 2\n",
                    "test_hint": "Call `list(gen())` twice.",
                    "solution": "def gen(): yield 1; yield 2\nprint(list(gen()), list(gen()))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch13-t04-q1",
                    "type": "concept",
                    "prompt": "After a generator finishes yielding all items, what happens if you loop over that SAME generator object again?",
                    "options": ["It automatically restarts from item 1.", "It yields nothing (already exhausted).", "It raises `MemoryError`.", "It yields items in reverse."],
                    "answer_index": 1,
                    "explanation": "Generators are one-pass iterators; create a new generator for another pass.",
                }
            ],
        ),
    ],
    "py-ch14-closures-decorators": [
        _unit(
            title="14.1 Closures",
            summary="Create functions that remember bindings from their enclosing scope even after the outer function has returned.",
            why_it_exists="Closures let you build customized function factories without boilerplate classes — and are the exact foundation of decorators.",
            concept_paragraphs=[
                "When an inner function references a variable (`factor`) from its enclosing function and is returned, Python keeps that binding alive inside a **closure**.",
            ],
            analogy="A function carrying a tiny backpack packed with the variables that existed when it was created.",
            syntax_variations=[
                {"label": "Multiplier Factory", "code": "def make_multiplier(factor):\n    def multiply(number): return number * factor\n    return multiply"},
            ],
            demos=[
                {
                    "title": "double and triple closures",
                    "code": "def make_multiplier(factor):\n    def multiply(number):\n        return number * factor\n    return multiply\n\ndouble = make_multiplier(2)\ntriple = make_multiplier(3)\nprint(double(10), triple(10))",
                    "expected_output": "20 30",
                    "line_by_line": [{"line": "double = make_multiplier(2)", "explanation": "Remembers `factor = 2` even after `make_multiplier` returned."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch14-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Write `make_power(exp)` returning a function that raises `x ** exp`.",
                    "starter_code": "def make_power(exp):\n    pass\n",
                    "hints": ["Return an inner `def power(x): return x ** exp`."],
                    "solution": "def make_power(exp):\n    def power(x): return x ** exp\n    return power\nsquare = make_power(2)\nprint(square(6))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch14-t01-i1",
                    "difficulty": "medium",
                    "prompt": "Write `make_greeter(prefix)` producing `hello('Asha') -> 'Hello, Asha!'`.",
                    "starter_code": "def make_greeter(prefix):\n    pass\n",
                    "test_hint": "Close over `prefix`.",
                    "solution": "def make_greeter(prefix):\n    return lambda name: f'{prefix}, {name}!'\nhi = make_greeter('Hello')\nprint(hi('Asha'))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch14-t01-q1",
                    "type": "concept",
                    "prompt": "What does a closure remember?",
                    "options": ["Variables from its enclosing scope even after the outer function returns.", "All local variables of its caller.", "Only class attributes.", "Only global integers."],
                    "answer_index": 0,
                    "explanation": "A closure captures free variables from its enclosing lexical scope.",
                }
            ],
        ),
        _unit(
            title="14.2 A basic decorator",
            summary="Wrap functions with `@decorator` syntax — understanding it is literally sugar for `greet = announce(greet)`.",
            why_it_exists="Adds cross-cutting behavior (logging, timing, validation, caching, auth) cleanly without duplicating code inside every function.",
            concept_paragraphs=[
                "A decorator accepts a callable and returns a replacement callable. The wrapper uses `*args, **kwargs` so it works with any function signature and returns the original function's return value.",
            ],
            analogy="Gift-wrapping a box: you add a ribbon before/after while keeping the gift inside unchanged.",
            syntax_variations=[
                {"label": "Equivalent Syntax", "code": "@announce\ndef greet(name): ...\n# == greet = announce(greet)"},
            ],
            demos=[
                {
                    "title": "announce decorator",
                    "code": "def announce(func):\n    def wrapper(*args, **kwargs):\n        print(\"Calling function...\")\n        result = func(*args, **kwargs)\n        print(\"Function finished\")\n        return result\n    return wrapper\n\n@announce\ndef greet(name):\n    return f\"Hello, {name}\"\n\nprint(greet(\"Asha\"))",
                    "expected_output": "Calling function...\nFunction finished\nHello, Asha",
                    "line_by_line": [{"line": "return result", "explanation": "Don't forget to return `func`'s result or decorated functions will return `None`!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch14-t02-g1",
                    "difficulty": "medium",
                    "prompt": "Write a `@double_result` decorator that multiplies a function's numeric return value by 2.",
                    "starter_code": "def double_result(func):\n    pass\n",
                    "hints": ["Return `func(*args, **kwargs) * 2` inside `wrapper`."],
                    "solution": "def double_result(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs) * 2\n    return wrapper\n@double_result\ndef add(a, b): return a + b\nprint(add(3, 4))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch14-t02-i1",
                    "difficulty": "medium",
                    "prompt": "Write a decorator `@uppercase_output` that uppercases a string return value.",
                    "starter_code": "# decorate greet()\n",
                    "test_hint": "`return func(*args, **kwargs).upper()`.",
                    "solution": "def uppercase_output(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs).upper()\n    return wrapper\n@uppercase_output\ndef msg(): return 'hello'\nprint(msg())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch14-t02-q1",
                    "type": "concept",
                    "prompt": "What is `@dec` directly above `def foo(): ...` equivalent to?",
                    "options": ["dec = foo()", "foo = dec(foo)", "foo(dec)", "import dec"],
                    "answer_index": 1,
                    "explanation": "Python passes `foo` to `dec` and rebinds `foo` to the returned wrapper.",
                }
            ],
        ),
        _unit(
            title="14.3 Preserve metadata with functools.wraps",
            summary="Always decorate inner wrappers with `@wraps(func)` so `__name__`, `__doc__`, and debugging traces stay accurate.",
            why_it_exists="Without `@wraps`, every decorated function reports `__name__ == 'wrapper'`, breaking docs and logging.",
            concept_paragraphs=[
                "Importing `from functools import wraps` and placing `@wraps(func)` above `def wrapper(...)` copies metadata onto the wrapper automatically.",
            ],
            analogy="Copying the original product label onto the outer shipping box so warehouse scanners still know what's inside.",
            syntax_variations=[
                {"label": "@wraps(func)", "code": "from functools import wraps\ndef announce(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs)\n    return wrapper"},
            ],
            demos=[
                {
                    "title": "Preserving __name__",
                    "code": "from functools import wraps\n\ndef announce(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        print(f\"Running {func.__name__}\")\n        return func(*args, **kwargs)\n    return wrapper\n\n@announce\ndef compute():\n    \"\"\"Does math.\"\"\"\n    return 42\n\nprint(compute(), compute.__name__, compute.__doc__)",
                    "expected_output": "Running compute\n42 compute Does math.",
                    "line_by_line": [{"line": "compute.__name__", "explanation": "Stays `'compute'` instead of `'wrapper'` thanks to `@wraps`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch14-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Add `@wraps(func)` to a pass-through decorator and verify `f.__name__` is preserved.",
                    "starter_code": "from functools import wraps\n",
                    "hints": ["Place `@wraps(func)` right above `def wrapper`."],
                    "solution": "from functools import wraps\ndef deco(f):\n    @wraps(f)\n    def w(*a, **k): return f(*a, **k)\n    return w\n@deco\ndef sample(): return 1\nprint(sample.__name__)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch14-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Verify `sample.__doc__` is preserved with `@wraps`.",
                    "starter_code": "from functools import wraps\n",
                    "test_hint": "Add a docstring inside `sample`.",
                    "solution": "from functools import wraps\ndef deco(f):\n    @wraps(f)\n    def w(*a, **k): return f(*a, **k)\n    return w\n@deco\ndef sample():\n    \"\"\"Keep me.\"\"\"\n    return 1\nprint(sample.__doc__)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch14-t03-q1",
                    "type": "concept",
                    "prompt": "What problem does `@functools.wraps(func)` solve?",
                    "options": ["Speeds up recursion.", "Preserves the wrapped function's `__name__`, `__doc__`, and metadata.", "Prevents exceptions.", "Caches return values."],
                    "answer_index": 1,
                    "explanation": "`@wraps` copies metadata from the original function onto the wrapper.",
                }
            ],
        ),
        _unit(
            title="14.4 Decorators with arguments",
            summary="Add one outer factory layer (`repeat(times) -> decorator -> wrapper`) to parameterize decorators.",
            why_it_exists="Powers real-world Python patterns like `@lru_cache(maxsize=128)` and `@repeat(3)`.",
            concept_paragraphs=[
                "A parameterized decorator is a function that **returns a decorator**: `@repeat(3)` calls `repeat(3)` first, then applies the returned `decorator` to `say_hi`.",
            ],
            analogy="A custom rubber-stamp maker: first tell it 'repeat 3 times' (`repeat(3)`), then stamp the function.",
            syntax_variations=[
                {"label": "3-Layer Decorator", "code": "def repeat(times):\n    def decorator(func):\n        @wraps(func)\n        def wrapper(*args, **kwargs): ...\n        return wrapper\n    return decorator"},
            ],
            demos=[
                {
                    "title": "@repeat(3)",
                    "code": "from functools import wraps\n\ndef repeat(times):\n    def decorator(func):\n        @wraps(func)\n        def wrapper(*args, **kwargs):\n            result = None\n            for _ in range(times):\n                result = func(*args, **kwargs)\n            return result\n        return wrapper\n    return decorator\n\n@repeat(3)\ndef say_hi():\n    print(\"Hi\")\n\nsay_hi()",
                    "expected_output": "Hi\nHi\nHi",
                    "line_by_line": [{"line": "def repeat(times):", "explanation": "Captures `times=3` in closure and returns `decorator`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch14-t04-g1",
                    "difficulty": "medium",
                    "prompt": "Write `@prefix(tag)` that prepends `tag + ': '` to a function's string return value.",
                    "starter_code": "from functools import wraps\n",
                    "hints": ["Three nested defs: `prefix -> decorator -> wrapper`."],
                    "solution": "from functools import wraps\ndef prefix(tag):\n    def decorator(func):\n        @wraps(func)\n        def wrapper(*args, **kwargs):\n            return f'{tag}: {func(*args, **kwargs)}'\n        return wrapper\n    return decorator\n@prefix('INFO')\ndef msg(): return 'ready'\nprint(msg())",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch14-t04-i1",
                    "difficulty": "medium",
                    "prompt": "Write `@repeat(2)` around a function that returns `'ok'` and confirm it returns `'ok'`.",
                    "starter_code": "from functools import wraps\n",
                    "test_hint": "Save the last `result` and return it.",
                    "solution": "from functools import wraps\ndef repeat(n):\n    def dec(f):\n        @wraps(f)\n        def w(*a, **k):\n            res = None\n            for _ in range(n): res = f(*a, **k)\n            return res\n        return w\n    return dec\n@repeat(2)\ndef ping(): print('ping'); return 'ok'\nprint(ping())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch14-t04-q1",
                    "type": "concept",
                    "prompt": "How many nested `def` levels does a decorator factory taking arguments (like `@repeat(3)`) typically have?",
                    "options": ["1", "2", "3 (`factory -> decorator -> wrapper`)", "4"],
                    "answer_index": 2,
                    "explanation": "Outer accepts args, middle accepts `func`, inner runs at call time.",
                }
            ],
        ),
    ],
    "py-ch15-stdlib-toolkit": [
        _unit(
            title="15.1 collections (Counter, defaultdict, deque, ChainMap, namedtuple)",
            summary="Master Python's specialized container toolkit used across virtually every interview problem.",
            why_it_exists="Replaces brittle boilerplate dict/list code with clean, fast, battle-tested C implementations.",
            concept_paragraphs=[
                "Import only what you need: `from collections import Counter, defaultdict, deque, ChainMap, namedtuple`.",
                "`Counter` counts hashable items (`most_common`, `update`, `subtract`, `elements`). `defaultdict(factory)` auto-initializes missing keys (`list`, `int`, `set`). `deque` supports `O(1)` append/pop at **both** ends (essential for BFS queues & sliding windows!). `ChainMap` layers multiple dicts; `namedtuple` builds lightweight immutable records.",
            ],
            analogy="Specialty kitchen tools: a tally clicker (`Counter`), auto-labeled bins (`defaultdict`), a two-ended conveyor belt (`deque`), stacked transparent overlays (`ChainMap`), and named index cards (`namedtuple`).",
            syntax_variations=[
                {"label": "Core imports", "code": "from collections import Counter, defaultdict, deque, ChainMap, namedtuple"},
            ],
            tables=[
                {
                    "title": "Counter Methods (Handbook Table)",
                    "headers": ["Method", "Use"],
                    "rows": [
                        ["Counter(iterable)", "Count each item in an iterable."],
                        ["most_common(n=None)", "Return items and counts from most common to least common."],
                        ["update(iterable_or_mapping)", "Add counts from more data."],
                        ["subtract(iterable_or_mapping)", "Subtract counts; zero and negative counts can remain."],
                        ["elements()", "Iterate over items repeated according to positive integer counts."],
                    ],
                },
                {
                    "title": "deque Methods (Handbook Table)",
                    "headers": ["Method", "Use"],
                    "rows": [
                        ["append(x), appendleft(x)", "Add to right or left."],
                        ["pop(), popleft()", "Remove and return from right or left."],
                        ["extend(iterable), extendleft(iterable)", "Add multiple values at either end."],
                        ["rotate(n=1)", "Rotate right by n; negative n rotates left."],
                        ["clear(), count(x), remove(x)", "Clear, count or remove a value."],
                        ["deque(iterable, maxlen=n)", "Optionally keep only the most recent n items."],
                    ],
                },
            ],
            demos=[
                {
                    "title": "Counter, defaultdict, deque, ChainMap, namedtuple",
                    "code": "from collections import Counter, defaultdict, deque, ChainMap, namedtuple\nletters = Counter(\"banana\")\nprint(letters[\"a\"], letters.most_common(2))\ngroups = defaultdict(list)\ngroups[\"fruit\"].append(\"apple\")\nprint(dict(groups))\nq = deque([\"A\", \"B\"])\nq.append(\"C\"); q.appendleft(\"START\")\nprint(q.popleft(), q.pop())\nsettings = ChainMap({\"theme\": \"dark\"}, {\"theme\": \"light\", \"lang\": \"en\"})\nprint(settings[\"theme\"], settings[\"lang\"])\nPoint = namedtuple(\"Point\", [\"x\", \"y\"])\np = Point(3, 4)\nprint(p.x, p.y)",
                    "expected_output": "3 [('a', 3), ('n', 2)]\n{'fruit': ['apple']}\nSTART C\ndark en\n3 4",
                    "line_by_line": [{"line": "ChainMap(user, defaults)", "explanation": "Looks up keys in the first mapping, falling back to later mappings."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Group `['eat', 'tea', 'tan', 'ate', 'nat']` by sorted letters using `defaultdict(list)`.",
                    "starter_code": "from collections import defaultdict\nwords = ['eat', 'tea', 'tan', 'ate', 'nat']\n",
                    "hints": ["Key is `''.join(sorted(w))`."],
                    "solution": "from collections import defaultdict\nwords = ['eat', 'tea', 'tan', 'ate', 'nat']\ng = defaultdict(list)\nfor w in words:\n    g[''.join(sorted(w))].append(w)\nprint(list(g.values()))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Use `deque(maxlen=3)` to push 1, 2, 3, 4, 5 and print the remaining recent items.",
                    "starter_code": "from collections import deque\n",
                    "test_hint": "`list(d)` should be `[3, 4, 5]`.",
                    "solution": "from collections import deque\nd = deque(maxlen=3)\nfor x in [1, 2, 3, 4, 5]: d.append(x)\nprint(list(d))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t01-q1",
                    "type": "concept",
                    "prompt": "Why prefer `deque.popleft()` over `list.pop(0)` for a BFS queue?",
                    "options": ["`deque.popleft()` is O(1); `list.pop(0)` is O(n) due to shifting.", "`deque` sorts elements automatically.", "`list.pop(0)` raises an error.", "Both are O(log n)."],
                    "answer_index": 0,
                    "explanation": "A double-ended queue removes from either end in O(1).",
                }
            ],
            official_links=[{"label": "collections docs", "url": "https://docs.python.org/3/library/collections.html"}],
        ),
        _unit(
            title="15.2 heapq (min-heap & max-heap negation)",
            summary="Use Python's list-backed min-heap for O(log n) priority queues and simulate max-heaps via negation.",
            why_it_exists="Powers Dijkstra, Top-K elements, K-way merge, running medians, and scheduling.",
            concept_paragraphs=[
                "`heapq` maintains a **min-heap** inside a regular list (`heap[0]` is always the smallest item). It is NOT a fully sorted list.",
                "To simulate a **max-heap**, store negated numeric priorities (`-score`). For tuples, negate only the priority field (`(-priority, item)`), never the whole tuple!",
            ],
            analogy="A triage desk where the lowest ticket number (highest urgency) always sits on top.",
            syntax_variations=[
                {"label": "Max-heap simulation", "code": "max_heap = [-s for s in scores]\nheapq.heapify(max_heap)\nlargest = -heapq.heappop(max_heap)"},
            ],
            tables=[
                {
                    "title": "heapq Functions (Handbook Table)",
                    "headers": ["Function", "Use"],
                    "rows": [
                        ["heapify(list)", "Transform a list into a heap in place."],
                        ["heappush(heap, item)", "Push a new item."],
                        ["heappop(heap)", "Remove and return the smallest item."],
                        ["heappushpop(heap, item)", "Push item, then pop the smallest efficiently."],
                        ["heapreplace(heap, item)", "Pop smallest, then push item; heap must be non-empty."],
                        ["nlargest(n, iterable, key=None)", "Return n largest items."],
                        ["nsmallest(n, iterable, key=None)", "Return n smallest items."],
                        ["merge(*iterables, key=None)", "Lazily merge already sorted iterables."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Min-heap & max-heap negation",
                    "code": "import heapq\nvalues = [7, 2, 9, 1]\nheapq.heapify(values)\nheapq.heappush(values, 3)\nprint(heapq.heappop(values), heapq.nsmallest(2, values))\nscores = [40, 95, 70]\nmax_h = [-s for s in scores]\nheapq.heapify(max_h)\nprint(-heapq.heappop(max_h))",
                    "expected_output": "1 [2, 3]\n95",
                    "line_by_line": [{"line": "heapq.heapify(values)", "explanation": "Converts list to heap in place in O(n)."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Return the 2 largest elements from `[5, 1, 9, 3, 7]` using `heapq.nlargest`.",
                    "starter_code": "import heapq\nnums = [5, 1, 9, 3, 7]\n",
                    "hints": ["`heapq.nlargest(2, nums)`."],
                    "solution": "import heapq\nprint(heapq.nlargest(2, [5, 1, 9, 3, 7]))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t02-i1",
                    "difficulty": "medium",
                    "prompt": "Lazily merge `[1, 4, 7]` and `[2, 3, 8]` using `heapq.merge`.",
                    "starter_code": "import heapq\n",
                    "test_hint": "`list(heapq.merge([1, 4, 7], [2, 3, 8]))`.",
                    "solution": "import heapq\nprint(list(heapq.merge([1, 4, 7], [2, 3, 8])))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t02-q1",
                    "type": "concept",
                    "prompt": "What kind of heap does Python's `heapq` implement directly?",
                    "options": ["Max-heap", "Min-heap", "Balanced BST", "Fibonacci queue"],
                    "answer_index": 1,
                    "explanation": "`heapq` is a min-heap; negate numeric priorities to simulate a max-heap.",
                }
            ],
            official_links=[{"label": "heapq docs", "url": "https://docs.python.org/3/library/heapq.html"}],
        ),
        _unit(
            title="15.3 bisect (bisect_left, bisect_right, insort)",
            summary="Find exact insertion points in already-sorted lists in O(log n) binary search time.",
            why_it_exists="Eliminates off-by-one bugs for lower-bound / upper-bound lookups (and O(n log n) LIS!).",
            concept_paragraphs=[
                "The list **must already be sorted**. `bisect_left` returns the first index where `x` fits; `bisect_right` (alias `bisect`) returns the index *after* existing equal values.",
                "Finding the index is `O(log n)`; calling `insort` to insert into a Python list still shifts elements in `O(n)`.",
            ],
            analogy="Sliding a new card into the leftmost or rightmost spot among matching cards in a sorted deck.",
            syntax_variations=[
                {"label": "Lower & Upper Bounds", "code": "from bisect import bisect_left, bisect_right, insort\nbisect_left([10, 20, 20, 40], 20)   # 1\nbisect_right([10, 20, 20, 40], 20)  # 3"},
            ],
            tables=[
                {
                    "title": "bisect Functions (Handbook Table)",
                    "headers": ["Function", "Use"],
                    "rows": [
                        ["bisect_left(a, x)", "Find leftmost insertion position for x."],
                        ["bisect_right(a, x)", "Find insertion position after existing equal values."],
                        ["bisect(a, x)", "Alias of bisect_right."],
                        ["insort_left(a, x)", "Insert x at the leftmost correct position."],
                        ["insort_right(a, x)", "Insert x after existing equal values."],
                        ["insort(a, x)", "Alias of insort_right."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "bisect_left, bisect_right, and insort",
                    "code": "from bisect import bisect_left, bisect_right, insort\nscores = [10, 20, 20, 40]\nprint(bisect_left(scores, 20), bisect_right(scores, 20))\ninsort(scores, 30)\nprint(scores)",
                    "expected_output": "1 3\n[10, 20, 20, 30, 40]",
                    "line_by_line": [{"line": "bisect_right - bisect_left", "explanation": "Counts occurrences of `20` in a sorted list in O(log n)!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Count occurrences of `5` in `[1, 2, 5, 5, 5, 9]` using `bisect_right - bisect_left`.",
                    "starter_code": "from bisect import bisect_left, bisect_right\na = [1, 2, 5, 5, 5, 9]\n",
                    "hints": ["Subtract `bisect_left(a, 5)` from `bisect_right(a, 5)`."],
                    "solution": "from bisect import bisect_left, bisect_right\na = [1, 2, 5, 5, 5, 9]\nprint(bisect_right(a, 5) - bisect_left(a, 5))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Maintain a sorted list while inserting `[40, 10, 30, 20]` using `insort`.",
                    "starter_code": "from bisect import insort\narr = []\n",
                    "test_hint": "Loop over values and call `insort(arr, v)`.",
                    "solution": "from bisect import insort\narr = []\nfor v in [40, 10, 30, 20]: insort(arr, v)\nprint(arr)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t03-q1",
                    "type": "output",
                    "prompt": "What does `bisect_left([10, 20, 20, 40], 20)` return?",
                    "options": ["0", "1", "2", "3"],
                    "answer_index": 1,
                    "explanation": "Index 1 is the leftmost valid insertion slot for `20`.",
                }
            ],
            official_links=[{"label": "bisect docs", "url": "https://docs.python.org/3/library/bisect.html"}],
        ),
        _unit(
            title="15.4 itertools (chain, combinations, permutations, product, accumulate, islice, groupby, pairwise)",
            summary="Compose lazy, memory-efficient iterators for combinatorics, running sums, slicing streams, and adjacent pairs.",
            why_it_exists="Saves dozens of error-prone nested loops and keeps combinatorial generation lazy.",
            concept_paragraphs=[
                "Almost every `itertools` function returns a lazy iterator. Caution: `combinations` and `permutations` can grow explosively — keep them as iterators instead of calling `list(...)` on huge inputs.",
                "Remember for `groupby`: it groups **adjacent** equal keys only, so sort by the key first when global groups are needed.",
            ],
            analogy="Modular iterator LEGO bricks that snap together without building huge intermediate lists.",
            syntax_variations=[
                {"label": "Combinatorics & Running Sum", "code": "from itertools import combinations, permutations, product, accumulate, pairwise"},
            ],
            tables=[
                {
                    "title": "itertools Functions (Handbook Table)",
                    "headers": ["Function", "What it produces"],
                    "rows": [
                        ["chain(a, b, ...)", "One iterator that runs through inputs one after another."],
                        ["combinations(items, r)", "Selections of r items where order does not matter."],
                        ["permutations(items, r=None)", "Selections where order matters."],
                        ["product(a, b, ...)", "Cartesian product of input iterables."],
                        ["accumulate(items, func=...)", "Running accumulated results, such as running sums."],
                        ["count(start=0, step=1)", "An unbounded arithmetic sequence."],
                        ["cycle(items)", "Repeat the input indefinitely."],
                        ["repeat(value, times=None)", "Repeat one value."],
                        ["islice(iterable, start, stop, step)", "Slice an iterator without materialising it."],
                        ["groupby(iterable, key=None)", "Group adjacent equal keys; sort first if global groups are needed."],
                        ["pairwise(iterable)", "Produce overlapping adjacent pairs."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "combinations, permutations, product, accumulate",
                    "code": "from itertools import combinations, permutations, product, accumulate, pairwise\nprint(list(combinations([1, 2, 3], 2)))\nprint(list(permutations([\"A\", \"B\"], 2)))\nprint(list(product([\"S\", \"M\"], [\"red\", \"blue\"])))\nprint(list(accumulate([2, 3, 4])))\nprint(list(pairwise([10, 20, 30])))",
                    "expected_output": "[(1, 2), (1, 3), (2, 3)]\n[('A', 'B'), ('B', 'A')]\n[('S', 'red'), ('S', 'blue'), ('M', 'red'), ('M', 'blue')]\n[2, 5, 9]\n[(10, 20), (20, 30)]",
                    "line_by_line": [{"line": "accumulate([2, 3, 4])", "explanation": "Instant prefix sums iterator!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Compute prefix sums of `[5, 1, 3, 2]` using `itertools.accumulate`.",
                    "starter_code": "from itertools import accumulate\n",
                    "hints": ["`list(accumulate([5, 1, 3, 2]))`."],
                    "solution": "from itertools import accumulate\nprint(list(accumulate([5, 1, 3, 2])))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Take the first 4 numbers from infinite `count(10, 5)` using `islice`.",
                    "starter_code": "from itertools import count, islice\n",
                    "test_hint": "`list(islice(count(10, 5), 4))`.",
                    "solution": "from itertools import count, islice\nprint(list(islice(count(10, 5), 4)))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t04-q1",
                    "type": "concept",
                    "prompt": "What is required before using `itertools.groupby()` to produce global groups?",
                    "options": ["Convert to a set.", "Sort the input by the same grouping key first.", "Wrap in `deque`.", "Nothing — it sorts automatically."],
                    "answer_index": 1,
                    "explanation": "`groupby()` only merges consecutive/adjacent equal keys.",
                }
            ],
            official_links=[{"label": "itertools docs", "url": "https://docs.python.org/3/library/itertools.html"}],
        ),
        _unit(
            title="15.5 functools (cache, lru_cache, cmp_to_key, partial, reduce, wraps)",
            summary="Turn recursive DP into memoized DP in one line (`@cache` / `@lru_cache`), adapt comparators, prefill args, and preserve metadata.",
            why_it_exists="`@cache` and `@lru_cache` turn exponential recursion into polynomial top-down DP cleanly; `cmp_to_key` handles tricky custom orderings like Largest Number.",
            concept_paragraphs=[
                "Arguments to `@cache` / `@lru_cache` must be **hashable** (use `tuple` instead of `list`!).",
            ],
            analogy="A sticky-note pad next to a recursive function so it never recomputes the exact same input twice.",
            syntax_variations=[
                {"label": "Memoized Recursion", "code": "from functools import cache, lru_cache, cmp_to_key, partial, reduce, wraps"},
            ],
            tables=[
                {
                    "title": "functools Tools (Handbook Table)",
                    "headers": ["Function / decorator", "Use"],
                    "rows": [
                        ["cache(func)", "Unbounded memoisation cache for hashable arguments."],
                        ["lru_cache(maxsize=128)", "Memoise function results with a least-recently-used cache."],
                        ["cmp_to_key(compare)", "Convert an old-style two-item comparator into a sorting key."],
                        ["partial(func, ...args, **kwargs)", "Pre-fill some arguments of a function."],
                        ["reduce(func, iterable[, initial])", "Combine values cumulatively into one result."],
                        ["wraps(original_func)", "Preserve wrapped function metadata when writing decorators."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "lru_cache, partial, and reduce",
                    "code": "from functools import lru_cache, partial, reduce\n@lru_cache(maxsize=None)\ndef ways(n):\n    if n <= 1: return 1\n    return ways(n - 1) + ways(n - 2)\n\nadd_five = partial(lambda a, b: a + b, 5)\nprint(ways(10), add_five(7), reduce(lambda a, b: a + b, [1, 2, 3, 4], 0))",
                    "expected_output": "89 12 10",
                    "line_by_line": [{"line": "@lru_cache(maxsize=None)", "explanation": "Caches every `(n,)` result so `ways(35)` runs in microseconds."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t05-g1",
                    "difficulty": "medium",
                    "prompt": "Use `cmp_to_key` to sort `['3', '30', '34', '5', '9']` to form the largest concatenated number.",
                    "starter_code": "from functools import cmp_to_key\nnums = ['3', '30', '34', '5', '9']\n",
                    "hints": ["Compare `a + b` vs `b + a`."],
                    "solution": "from functools import cmp_to_key\nnums = ['3', '30', '34', '5', '9']\ndef cmp(a, b): return -1 if a + b > b + a else (1 if a + b < b + a else 0)\nprint(''.join(sorted(nums, key=cmp_to_key(cmp))))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Use `partial(int, base=2)` to convert `['101', '1110']` from binary strings to ints.",
                    "starter_code": "from functools import partial\n",
                    "test_hint": "`bin_int = partial(int, base=2)`.",
                    "solution": "from functools import partial\nbin_int = partial(int, base=2)\nprint(list(map(bin_int, ['101', '1110'])))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t05-q1",
                    "type": "concept",
                    "prompt": "What requirement must arguments passed to a `@cache`-decorated function satisfy?",
                    "options": ["Must be strings.", "Must be hashable.", "Must be sorted.", "Must be positive integers."],
                    "answer_index": 1,
                    "explanation": "Memoization stores arguments as dictionary keys, so they must be hashable.",
                }
            ],
            official_links=[{"label": "functools docs", "url": "https://docs.python.org/3/library/functools.html"}],
        ),
        _unit(
            title="15.6 math (gcd, lcm, sqrt, isqrt, ceil, floor, factorial, comb, perm, prod, inf/nan)",
            summary="Use exact integer math helpers (`isqrt`, `gcd`, `lcm`, `comb`) and safe sentinel constants (`math.inf`).",
            why_it_exists="Prefer `math.isqrt(n)` over `int(math.sqrt(n))` to avoid float precision errors on huge integers!",
            concept_paragraphs=[
                "`math.gcd` and `math.lcm` accept multiple arguments in modern Python. `math.inf` is strictly larger than any finite integer.",
            ],
            analogy="Exact engineering instruments instead of hand-drawn approximations.",
            syntax_variations=[
                {"label": "Math Helpers", "code": "math.gcd(24, 18)   # 6\nmath.lcm(4, 6)     # 12\nmath.isqrt(30)     # 5\nmath.comb(5, 2)    # 10"},
            ],
            tables=[
                {
                    "title": "math Module Toolkit (Handbook Table)",
                    "headers": ["Function / constant", "Use"],
                    "rows": [
                        ["gcd(a, b, ...)", "Greatest common divisor."],
                        ["lcm(a, b, ...)", "Least common multiple."],
                        ["sqrt(x), isqrt(n)", "Floating-point square root; integer floor square root."],
                        ["ceil(x), floor(x)", "Round toward positive or negative infinity."],
                        ["factorial(n)", "Factorial of a non-negative integer."],
                        ["comb(n, r), perm(n, r)", "Combinations and permutations counts."],
                        ["prod(iterable, start=1)", "Multiply values together."],
                        ["isfinite(x), isinf(x), isnan(x)", "Check special floating-point values."],
                        ["pi, e, inf, nan", "Useful mathematical constants."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "math functions in action",
                    "code": "import math\nprint(math.gcd(24, 18), math.lcm(4, 6), math.isqrt(30))\nprint(math.ceil(3.2), math.comb(5, 2), math.prod([2, 3, 4]))\nprint(math.inf > 10**100)",
                    "expected_output": "6 12 5\n4 10 24\nTrue",
                    "line_by_line": [{"line": "math.isqrt(30)", "explanation": "Exact integer floor square root -> 5."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Compute `n choose r` for `n=10, r=3` and the product of `[2, 5, 7]`.",
                    "starter_code": "import math\n",
                    "hints": ["`math.comb(10, 3)` and `math.prod([2, 5, 7])`."],
                    "solution": "import math\nprint(math.comb(10, 3), math.prod([2, 5, 7]))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t06-i1",
                    "difficulty": "easy",
                    "prompt": "Find the ceiling of `17 / 5` using `math.ceil`.",
                    "starter_code": "import math\n",
                    "test_hint": "Should print `4`.",
                    "solution": "import math\nprint(math.ceil(17 / 5))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t06-q1",
                    "type": "concept",
                    "prompt": "Why prefer `math.isqrt(n)` over `int(math.sqrt(n))` for very large integers?",
                    "options": ["`isqrt` avoids floating-point rounding inaccuracy.", "`sqrt` only handles negative numbers.", "`isqrt` returns a complex number.", "There is no difference."],
                    "answer_index": 0,
                    "explanation": "`math.isqrt()` computes the exact integer floor square root without float conversion.",
                }
            ],
            official_links=[{"label": "math docs", "url": "https://docs.python.org/3/library/math.html"}],
        ),
        _unit(
            title="15.7 sys (stdin, readline, buffer.readline, setrecursionlimit, maxsize, argv)",
            summary="Use `sys` for fast I/O, command-line arguments, platform sentinels, and carefully managed recursion limits.",
            why_it_exists="Competitive programming and large-data scripts benefit from `sys.stdin.readline()`, while CLI tools read `sys.argv`.",
            concept_paragraphs=[
                "Only adjust `sys.setrecursionlimit()` thoughtfully — deep recursion can still overflow the C stack.",
            ],
            analogy="The control panel giving direct access to Python's runtime streams and arguments.",
            syntax_variations=[
                {"label": "Fast Input", "code": "import sys\n# numbers = list(map(int, sys.stdin.readline().split()))\nprint(sys.maxsize)"},
            ],
            tables=[
                {
                    "title": "sys Toolkit (Handbook Table)",
                    "headers": ["Name / function", "Use"],
                    "rows": [
                        ["sys.stdin", "Standard input stream."],
                        ["sys.stdin.readline()", "Read one line; often used for faster input than input()."],
                        ["sys.stdin.buffer.readline()", "Read a line as bytes for high-volume input."],
                        ["sys.setrecursionlimit(limit)", "Change recursion limit; use carefully."],
                        ["sys.maxsize", "Large platform-dependent integer often used as a practical sentinel."],
                        ["sys.argv", "Command-line arguments passed to the script."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Inspecting sys.maxsize and sys.getrecursionlimit()",
                    "code": "import sys\nprint(\"maxsize:\", sys.maxsize > 10**9)\nprint(\"default recursion limit:\", sys.getrecursionlimit())",
                    "expected_output": "maxsize: True\ndefault recursion limit: 1000",
                    "line_by_line": [{"line": "sys.getrecursionlimit()", "explanation": "Typically 1000 in CPython."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t07-g1",
                    "difficulty": "easy",
                    "prompt": "Print the current recursion limit using `sys.getrecursionlimit()`.",
                    "starter_code": "import sys\n",
                    "hints": ["Call `sys.getrecursionlimit()`."],
                    "solution": "import sys\nprint(sys.getrecursionlimit())",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t07-i1",
                    "difficulty": "easy",
                    "prompt": "Write the comment pattern showing how to parse space-separated ints with `sys.stdin.readline()`.",
                    "starter_code": "import sys\n",
                    "test_hint": "`list(map(int, sys.stdin.readline().split()))`.",
                    "solution": "import sys\n# nums = list(map(int, sys.stdin.readline().split()))\nprint(sys.maxsize > 0)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t07-q1",
                    "type": "concept",
                    "prompt": "Which attribute holds command-line arguments passed to a Python script?",
                    "options": ["sys.args", "sys.argv", "sys.cli", "sys.stdin"],
                    "answer_index": 1,
                    "explanation": "`sys.argv` is the list of command-line argument strings.",
                }
            ],
            official_links=[{"label": "sys docs", "url": "https://docs.python.org/3/library/sys.html"}],
        ),
        _unit(
            title="15.8 string constants and capwords",
            summary="Reuse `string.ascii_lowercase`, `ascii_uppercase`, `digits`, `punctuation`, `whitespace`, and `capwords()`.",
            why_it_exists="Cleaner and less error-prone than hand-typing `'abcdefghijklmnopqrstuvwxyz'` or punctuation lists.",
            concept_paragraphs=[
                "Useful in text analyzers, tokenizers, password validators, and alphabet-search BFS problems (like Word Ladder!).",
            ],
            analogy="Pre-printed character decks ready to deal whenever you parse or validate text.",
            syntax_variations=[
                {"label": "Character Constants", "code": "import string\nstring.ascii_lowercase\nstring.digits\nstring.punctuation"},
            ],
            demos=[
                {
                    "title": "Exploring string constants",
                    "code": "import string\nprint(string.ascii_lowercase)\nprint(string.digits)\nprint(string.capwords(\"hello python world\"))",
                    "expected_output": "abcdefghijklmnopqrstuvwxyz\n0123456789\nHello Python World",
                    "line_by_line": [{"line": "string.capwords(...)", "explanation": "Splits, capitalizes each word, and rejoins with single spaces."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t08-g1",
                    "difficulty": "easy",
                    "prompt": "Strip all punctuation characters from `'hello, world!'` using `string.punctuation`.",
                    "starter_code": "import string\ntext = 'hello, world!'\n",
                    "hints": ["Filter with `ch not in string.punctuation`."],
                    "solution": "import string\ntext = 'hello, world!'\nprint(''.join(ch for ch in text if ch not in string.punctuation))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t08-i1",
                    "difficulty": "easy",
                    "prompt": "Check whether `'abc123'` contains only characters in `string.ascii_lowercase + string.digits`.",
                    "starter_code": "import string\n",
                    "test_hint": "`set(s) <= set(allowed)`.",
                    "solution": "import string\nallowed = set(string.ascii_lowercase + string.digits)\nprint(all(ch in allowed for ch in 'abc123'))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t08-q1",
                    "type": "output",
                    "prompt": "What is `len(string.digits)`?",
                    "options": ["9", "10", "16", "26"],
                    "answer_index": 1,
                    "explanation": "`'0123456789'` has length 10.",
                }
            ],
        ),
        _unit(
            title="15.9 copy (shallow & deepcopy)",
            summary="Use `copy.copy()` for outer-container copies and `copy.deepcopy()` when nested mutable objects must be independent.",
            why_it_exists="Prevents subtle backtracking/grid-simulation bugs caused by shared nested lists (deepened in Chapter 16).",
            concept_paragraphs=[
                "A shallow copy copies only the top-level container; nested lists still share references. `deepcopy()` recursively clones nested containers too.",
            ],
            analogy="Photocopying a folder index (`copy`) vs photocopying every single document inside every subfolder (`deepcopy`).",
            syntax_variations=[
                {"label": "Shallow vs Deep", "code": "shallow = copy.copy(original)\ndeep = copy.deepcopy(original)"},
            ],
            demos=[
                {
                    "title": "Nested mutation contrast",
                    "code": "import copy\noriginal = [[1, 2], [3, 4]]\nshallow = copy.copy(original)\ndeep = copy.deepcopy(original)\noriginal[0].append(99)\nprint(\"shallow:\", shallow)\nprint(\"deep:\", deep)",
                    "expected_output": "shallow: [[1, 2, 99], [3, 4]]\ndeep: [[1, 2], [3, 4]]",
                    "line_by_line": [{"line": "original[0].append(99)", "explanation": "Visible in `shallow`, NOT visible in `deep`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t09-g1",
                    "difficulty": "easy",
                    "prompt": "Deep-copy `cfg = {'tags': ['a']}` and append `'b'` to the copy without altering `cfg`.",
                    "starter_code": "import copy\ncfg = {'tags': ['a']}\n",
                    "hints": ["Use `copy.deepcopy(cfg)`."],
                    "solution": "import copy\ncfg = {'tags': ['a']}\nclone = copy.deepcopy(cfg)\nclone['tags'].append('b')\nprint(cfg, clone)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t09-i1",
                    "difficulty": "easy",
                    "prompt": "Verify `shallow[0] is original[0]` is `True` and `deep[0] is original[0]` is `False`.",
                    "starter_code": "import copy\noriginal = [[1]]\n",
                    "test_hint": "Use `is` to check inner-list identity.",
                    "solution": "import copy\noriginal = [[1]]\nshallow = copy.copy(original)\ndeep = copy.deepcopy(original)\nprint(shallow[0] is original[0], deep[0] is original[0])",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t09-q1",
                    "type": "concept",
                    "prompt": "When mutating a nested list inside `original`, which copy stays completely unaffected?",
                    "options": ["Alias (`b = a`)", "Shallow copy (`copy.copy`)", "Deep copy (`copy.deepcopy`)", "List slice (`a[:]`)"],
                    "answer_index": 2,
                    "explanation": "Only `deepcopy` recursively clones nested mutable objects.",
                }
            ],
            official_links=[{"label": "copy docs", "url": "https://docs.python.org/3/library/copy.html"}],
        ),
        _unit(
            title="15.10 typing annotations",
            summary="Annotate cleanly with `Optional`, `Union`, `Any`, `Iterable`, `Iterator`, `Callable`, built-in generics (`list[int]`), and `T | None`.",
            why_it_exists="Improves IDE autocomplete, static checking, and clarity on complex data structures.",
            concept_paragraphs=[
                "Modern Python supports built-in generic annotations (`list[int]`, `dict[str, int]`, `tuple[int, ...]`) and union pipe syntax (`int | None` instead of `Optional[int]`).",
            ],
            analogy="Clear blueprint labels showing exactly what shape of data enters and leaves each function.",
            syntax_variations=[
                {"label": "Modern Typing", "code": "from typing import Optional, Union, Any, Iterable, Iterator, Callable\ndef first_item(values: Iterable[int]) -> int | None: ..."},
            ],
            demos=[
                {
                    "title": "Callable and Optional annotations",
                    "code": "from typing import Optional, Iterable, Callable\ndef first_item(values: Iterable[int]) -> Optional[int]:\n    for v in values:\n        return v\n    return None\n\ndef apply_twice(fn: Callable[[int], int], x: int) -> int:\n    return fn(fn(x))\n\nprint(first_item([5, 6]), apply_twice(lambda n: n + 2, 3))",
                    "expected_output": "5 7",
                    "line_by_line": [{"line": "Callable[[int], int]", "explanation": "Annotates a function taking one `int` and returning an `int`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t10-g1",
                    "difficulty": "easy",
                    "prompt": "Annotate `find_user(users: dict[str, int], name: str) -> int | None`.",
                    "starter_code": "def find_user(users, name):\n    return users.get(name)\n",
                    "hints": ["Add modern `list[...]`, `dict[...]`, `int | None` hints."],
                    "solution": "def find_user(users: dict[str, int], name: str) -> int | None:\n    return users.get(name)\nprint(find_user({'Asha': 1}, 'Asha'))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t10-i1",
                    "difficulty": "easy",
                    "prompt": "Annotate a variable holding arbitrary pairs of ints as `tuple[int, int]`.",
                    "starter_code": "pair = (3, 4)\n",
                    "test_hint": "`pair: tuple[int, int] = (3, 4)`.",
                    "solution": "pair: tuple[int, int] = (3, 4)\nprint(pair)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t10-q1",
                    "type": "concept",
                    "prompt": "In modern Python, what is equivalent to `Optional[int]`?",
                    "options": ["int & None", "int | None", "list[int]", "Any"],
                    "answer_index": 1,
                    "explanation": "`int | None` is the modern union syntax for `Optional[int]`.",
                }
            ],
            official_links=[{"label": "typing docs", "url": "https://docs.python.org/3/library/typing.html"}],
        ),
        _unit(
            title="15.11 json quick reference",
            summary="Recall the 4 core JSON calls instantly: `dumps`/`loads` (strings) and `dump`/`load` (files).",
            why_it_exists="Fast mental recall when persisting app state or parsing API payloads (full details in Ch 11.4).",
            concept_paragraphs=[
                "Remember the `s`: `dumps`/`loads` work with **strings**; `dump`/`load` work with **file objects**.",
            ],
            analogy="With `s` = string; without `s` = stream/file.",
            syntax_variations=[
                {"label": "4 JSON Functions", "code": "json.dumps(obj) / json.loads(text)\njson.dump(obj, file) / json.load(file)"},
            ],
            demos=[
                {
                    "title": "Quick round-trip",
                    "code": "import json\ns = json.dumps({\"ok\": True, \"items\": [1, 2]})\nprint(s, \"->\", json.loads(s)[\"items\"])",
                    "expected_output": "{\"ok\": true, \"items\": [1, 2]} -> [1, 2]",
                    "line_by_line": [{"line": "True -> true", "explanation": "JSON uses lowercase booleans automatically."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t11-g1",
                    "difficulty": "easy",
                    "prompt": "Serialize `[1, None, True]` with `json.dumps` and observe JSON literals.",
                    "starter_code": "import json\n",
                    "hints": ["`None -> null`, `True -> true`."],
                    "solution": "import json\nprint(json.dumps([1, None, True]))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t11-i1",
                    "difficulty": "easy",
                    "prompt": "Parse `'{\"count\": 5}'` and double the count.",
                    "starter_code": "import json\n",
                    "test_hint": "`json.loads(...)['count'] * 2`.",
                    "solution": "import json\nprint(json.loads('{\"count\": 5}')['count'] * 2)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t11-q1",
                    "type": "output",
                    "prompt": "How does Python `None` appear in JSON output?",
                    "options": ["None", "null", "undefined", "false"],
                    "answer_index": 1,
                    "explanation": "JSON encodes Python `None` as `null`.",
                }
            ],
            official_links=[{"label": "json docs", "url": "https://docs.python.org/3/library/json.html"}],
        ),
        _unit(
            title="15.12 Additional built-ins (abs, round, divmod, pow, isinstance, hasattr, getattr, dir, help, repr, str)",
            summary="Keep these 11 handy built-ins ready for modular exponentiation (`pow(a, b, mod)`), quotient/remainder (`divmod`), and introspection.",
            why_it_exists="`pow(a, b, mod)` runs binary exponentiation in O(log b) in C — huge for number-theory interview problems!",
            concept_paragraphs=[
                "Highlight: `pow(2, 1000, 1_000_000_007)` computes modular exponentiation efficiently without ever constructing the giant `2**1000` intermediate.",
            ],
            analogy="Inspection mirrors (`dir`, `repr`, `getattr`) and math shortcuts (`divmod`, `pow`) built right into Python.",
            syntax_variations=[
                {"label": "Power & Divmod", "code": "q, r = divmod(17, 5)        # (3, 2)\npow(2, 10, 1000)            # 24"},
            ],
            tables=[
                {
                    "title": "Additional Built-ins (Handbook Table)",
                    "headers": ["Built-in", "Typical use"],
                    "rows": [
                        ["abs(x)", "Absolute value."],
                        ["round(x, ndigits)", "Round a number for display or calculation; understand floating-point rounding."],
                        ["divmod(a, b)", "Return quotient and remainder as a tuple."],
                        ["pow(a, b[, mod])", "Exponentiation, optionally modulo."],
                        ["isinstance(obj, type)", "Check whether an object is an instance of a type or subclass."],
                        ["hasattr(obj, name), getattr(obj, name)", "Inspect and retrieve attributes."],
                        ["dir(obj), help(obj)", "Explore available names and documentation."],
                        ["repr(obj), str(obj)", "Developer representation and human-readable string."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "divmod, pow with mod, and introspection",
                    "code": "print(abs(-7), divmod(17, 5), pow(2, 10, 1000))\nprint(isinstance(True, int), repr(\"hi \"))",
                    "expected_output": "7 (3, 2) 24\nTrue 'hi '",
                    "line_by_line": [{"line": "pow(2, 10, 1000)", "explanation": "Fast modular exponentiation: 1024 % 1000 == 24."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch15-t12-g1",
                    "difficulty": "easy",
                    "prompt": "Compute `3**20 % 1_000_000_007` using 3-argument `pow()`.",
                    "starter_code": "# use pow(base, exp, mod)\n",
                    "hints": ["`pow(3, 20, 1_000_000_007)`."],
                    "solution": "print(pow(3, 20, 1_000_000_007))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch15-t12-i1",
                    "difficulty": "easy",
                    "prompt": "Split `125` seconds into `(minutes, seconds)` using `divmod()`.",
                    "starter_code": "secs = 125\n",
                    "test_hint": "`m, s = divmod(secs, 60)`.",
                    "solution": "m, s = divmod(125, 60)\nprint(m, s)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch15-t12-q1",
                    "type": "output",
                    "prompt": "What does `divmod(17, 5)` return?",
                    "options": ["(3, 2)", "(2, 3)", "3.4", "12"],
                    "answer_index": 0,
                    "explanation": "17 // 5 = 3, 17 % 5 = 2 -> `(3, 2)`.",
                }
            ],
            official_links=[{"label": "Built-in Functions docs", "url": "https://docs.python.org/3/library/functions.html"}],
        ),
    ],
}
