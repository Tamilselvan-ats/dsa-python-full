"""Canonical Python Handbook Lessons — Part 5: Chapters 16 to 19 + Appendix + Official Links."""

from __future__ import annotations

from app.content.python.part1_foundations import _unit

APPENDIX_INDEX = [
    {"module": "collections", "tools": "Counter, defaultdict, deque, ChainMap, namedtuple", "reason": "Counting, grouped values, double-ended queues and layered mappings."},
    {"module": "heapq", "tools": "heapify, heappush, heappop, nlargest, nsmallest", "reason": "Maintain a min-heap / priority queue."},
    {"module": "bisect", "tools": "bisect_left, bisect_right, insort", "reason": "Find insertion points in an already sorted list."},
    {"module": "itertools", "tools": "chain, combinations, permutations, product, accumulate, islice", "reason": "Build efficient iterators and combinations of items."},
    {"module": "functools", "tools": "cache, lru_cache, partial, reduce, wraps, cmp_to_key", "reason": "Caching, function adaptation and decorators."},
    {"module": "math / sys", "tools": "gcd, lcm, isqrt, inf; stdin, setrecursionlimit, argv", "reason": "Mathematical helpers and interpreter / input access."},
    {"module": "copy / string", "tools": "copy, deepcopy; ascii_lowercase, digits, punctuation", "reason": "Copy nested objects and use character constants."},
    {"module": "typing / json", "tools": "Optional, Union, Any, Iterable, Callable; dumps, loads, dump, load", "reason": "Type annotations and structured text data."},
]

OFFICIAL_DOCS_LINKS = [
    {"label": "Python Tutorial", "url": "https://docs.python.org/3/tutorial/"},
    {"label": "Built-in Functions", "url": "https://docs.python.org/3/library/functions.html"},
    {"label": "Built-in Types", "url": "https://docs.python.org/3/library/stdtypes.html"},
    {"label": "collections", "url": "https://docs.python.org/3/library/collections.html"},
    {"label": "heapq", "url": "https://docs.python.org/3/library/heapq.html"},
    {"label": "bisect", "url": "https://docs.python.org/3/library/bisect.html"},
    {"label": "itertools", "url": "https://docs.python.org/3/library/itertools.html"},
    {"label": "functools", "url": "https://docs.python.org/3/library/functools.html"},
    {"label": "math", "url": "https://docs.python.org/3/library/math.html"},
    {"label": "sys", "url": "https://docs.python.org/3/library/sys.html"},
    {"label": "copy", "url": "https://docs.python.org/3/library/copy.html"},
    {"label": "typing", "url": "https://docs.python.org/3/library/typing.html"},
    {"label": "json", "url": "https://docs.python.org/3/library/json.html"},
    {"label": "unittest", "url": "https://docs.python.org/3/library/unittest.html"},
]

CHAPTERS_16_TO_19: dict[str, list[dict]] = {
    "py-ch16-mutability-hashing": [
        _unit(
            title="16.1 Mutable versus immutable",
            summary="Know exactly which built-in types change in place (`list`, `dict`, `set`, `bytearray`) vs produce new objects (`int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `bytes`, `NoneType`).",
            why_it_exists="Explains aliasing, safe default args, dict key eligibility, and unexpected side effects in functions.",
            concept_paragraphs=[
                "Mutable objects can be modified in place after creation. Immutable objects cannot — operations that look like edits (`name.upper()`) create a new object and rebind the name.",
            ],
            analogy="A whiteboard (`mutable`) lets you erase and edit in place; a printed ticket (`immutable`) forces printing a new ticket.",
            syntax_variations=[
                {"label": "Mutation vs Rebinding", "code": "name = 'cat'\nname = name.upper()  # new string\nscores = [10, 20]\nscores.append(30)    # same list mutated"},
            ],
            tables=[
                {
                    "title": "Mutable vs Immutable Objects (Handbook Table)",
                    "headers": ["Common mutable objects", "Common immutable objects"],
                    "rows": [["list, dict, set, bytearray", "int, float, bool, str, tuple, frozenset, bytes, NoneType"]],
                }
            ],
            demos=[
                {
                    "title": "Object identity (`id()`) before & after",
                    "code": "s = \"cat\"\ns_id = id(s)\ns = s.upper()\nprint(\"str same object?\", id(s) == s_id)\nlst = [10, 20]\nlst_id = id(lst)\nlst.append(30)\nprint(\"list same object?\", id(lst) == lst_id)",
                    "expected_output": "str same object? False\nlist same object? True",
                    "line_by_line": [{"line": "lst.append(30)", "explanation": "Modifies existing object in place — same `id()`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch16-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Verify `frozenset([1, 2])` can be used as a dict key whereas `set([1, 2])` cannot.",
                    "starter_code": "fs = frozenset([1, 2])\n",
                    "hints": ["Store `{fs: 'ok'}` and print it."],
                    "solution": "fs = frozenset([1, 2])\nprint({fs: 'ok'})",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch16-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Check whether `id()` changes after `t = (1, 2); t = t + (3,)`.",
                    "starter_code": "t = (1, 2)\n",
                    "test_hint": "Tuples are immutable, so `+` creates a new tuple object.",
                    "solution": "t = (1, 2)\nold = id(t)\nt = t + (3,)\nprint(id(t) == old)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch16-t01-q1",
                    "type": "concept",
                    "prompt": "Which of these is immutable?",
                    "options": ["list", "dict", "frozenset", "bytearray"],
                    "answer_index": 2,
                    "explanation": "`frozenset` is the immutable counterpart of `set`.",
                }
            ],
        ),
        _unit(
            title="16.2 Aliasing and references",
            summary="Distinguish `a == c` (equal values) from `a is b` (same object reference) cleanly.",
            why_it_exists="Explains why mutating a list inside a function changes the caller's list too.",
            concept_paragraphs=[
                "Assignment binds another name to the same object. Use `is` for identity, `==` for equality.",
            ],
            analogy="Two shortcuts on your desktop opening the exact same document.",
            syntax_variations=[
                {"label": "Alias vs Equal Copy", "code": "a = [1, 2]\nb = a\nb.append(3)\nc = [1, 2, 3]\na is b  # True\na == c  # True\na is c  # False"},
            ],
            demos=[
                {
                    "title": "Identity vs equality",
                    "code": "a = [1, 2]\nb = a\nb.append(3)\nc = [1, 2, 3]\nprint(a, a is b, a == c, a is c)",
                    "expected_output": "[1, 2, 3] True True False",
                    "line_by_line": [{"line": "a is c", "explanation": "Equal contents, separate memory objects -> `False`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch16-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Write a function `append_safe(lst, x)` that returns a new list without mutating the caller's list.",
                    "starter_code": "def append_safe(lst, x):\n    pass\n",
                    "hints": ["`return lst + [x]`."],
                    "solution": "def append_safe(lst, x): return lst + [x]\norig = [1, 2]\nprint(append_safe(orig, 3), orig)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch16-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Show `a = [1]; b = a[:]; print(a == b, a is b)`.",
                    "starter_code": "a = [1]\n",
                    "test_hint": "Slicing creates a new outer list.",
                    "solution": "a = [1]\nb = a[:]\nprint(a == b, a is b)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch16-t02-q1",
                    "type": "output",
                    "prompt": "What prints?\n```python\na = [1, 2]\nb = a\nb = [9]\nprint(a)\n```",
                    "options": ["[9]", "[1, 2]", "[1, 2, 9]", "Error"],
                    "answer_index": 1,
                    "explanation": "Rebinding `b = [9]` does NOT mutate `a` — it just moves label `b` to a new list!",
                }
            ],
        ),
        _unit(
            title="16.3 Shallow copy versus deep copy",
            summary="Predict accurately when `copy.copy()` shares nested objects and when `copy.deepcopy()` isolates them.",
            why_it_exists="Backtracking boards, graphs, and config overrides frequently fail when only shallow-copied.",
            concept_paragraphs=[
                "Shallow copy creates a new outer container pointing to the **same nested objects**. Deep copy recursively copies nested objects too (slower, so use deliberately).",
            ],
            analogy="Copying a playlist link (`shallow`) vs downloading independent copies of every MP3 file (`deep`).",
            syntax_variations=[
                {"label": "copy vs deepcopy", "code": "shallow = copy.copy(original)\ndeep = copy.deepcopy(original)"},
            ],
            demos=[
                {
                    "title": "Shallow shares inner list; deep isolates",
                    "code": "import copy\noriginal = [[1, 2], [3, 4]]\nshallow = copy.copy(original)\ndeep = copy.deepcopy(original)\noriginal[0].append(99)\nprint(\"orig:\", original)\nprint(\"shallow:\", shallow)\nprint(\"deep:\", deep)",
                    "expected_output": "orig: [[1, 2, 99], [3, 4]]\nshallow: [[1, 2, 99], [3, 4]]\ndeep: [[1, 2], [3, 4]]",
                    "line_by_line": [{"line": "shallow", "explanation": "Shares `original[0]`, so `99` appears in both."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch16-t03-g1",
                    "difficulty": "medium",
                    "prompt": "Clone a 2D list `g = [[1, 2], [3, 4]]` using a list comprehension `[row[:] for row in g]` (faster than deepcopy for simple grids).",
                    "starter_code": "g = [[1, 2], [3, 4]]\n",
                    "hints": ["`clone = [row[:] for row in g]`."],
                    "solution": "g = [[1, 2], [3, 4]]\nclone = [row[:] for row in g]\nclone[0].append(5)\nprint(g, clone)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch16-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Mutate `shallow.append([5, 6])` and verify `original` length does NOT change (only inner lists are shared!).",
                    "starter_code": "import copy\norig = [[1, 2]]\n",
                    "test_hint": "Top-level container is separate in shallow copy.",
                    "solution": "import copy\norig = [[1, 2]]\nshallow = copy.copy(orig)\nshallow.append([5, 6])\nprint(len(orig), len(shallow))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch16-t03-q1",
                    "type": "output",
                    "prompt": "What prints?\n```python\norig = [[1], [2]]\nsh = orig.copy()\nsh[0].append(9)\nprint(orig[0])\n```",
                    "options": ["[1]", "[1, 9]", "[9]", "Error"],
                    "answer_index": 1,
                    "explanation": "`list.copy()` is shallow, so `sh[0]` and `orig[0]` are the exact same inner list.",
                }
            ],
        ),
        _unit(
            title="16.4 The nested-list multiplication pitfall",
            summary="Never write `[[0] * cols] * rows` for DP/grid matrices — always use `[[0] * cols for _ in range(rows)]`.",
            why_it_exists="One of the top Python interview bugs! Multiplying a list of lists duplicates the **same row reference** `rows` times.",
            concept_paragraphs=[
                "Setting `grid[0][0] = 9` on `[[0] * 3] * 2` modifies BOTH rows at once! A comprehension executes `[0] * 3` freshly on every iteration.",
            ],
            analogy="Photocopying the *same* sticky note address twice instead of buying two separate notebooks.",
            syntax_variations=[
                {"label": "Safe 2D Grid", "code": "grid = [[0] * 3 for _ in range(2)]"},
            ],
            demos=[
                {
                    "title": "Incorrect vs Correct 2D grid",
                    "code": "bad = [[0] * 3] * 2\nbad[0][0] = 9\nprint(\"bad:\", bad)\n\ngood = [[0] * 3 for _ in range(2)]\ngood[0][0] = 9\nprint(\"good:\", good)",
                    "expected_output": "bad: [[9, 0, 0], [9, 0, 0]]\ngood: [[9, 0, 0], [0, 0, 0]]",
                    "line_by_line": [{"line": "bad[0] is bad[1]", "explanation": "Is `True`! Both rows point to one list."}],
                }
            ],
            common_mistakes=[
                {
                    "title": "2D DP table initialized with `* rows`",
                    "wrong": "dp = [[0] * (n + 1)] * (m + 1)",
                    "right": "dp = [[0] * (n + 1) for _ in range(m + 1)]",
                    "explanation": "Use a list comprehension to allocate distinct row lists.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch16-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Build an independent 3x3 matrix of `False` values and set `[1][2] = True`.",
                    "starter_code": "# avoid [[False] * 3] * 3\n",
                    "hints": ["`visited = [[False] * 3 for _ in range(3)]`."],
                    "solution": "visited = [[False] * 3 for _ in range(3)]\nvisited[1][2] = True\nprint(visited)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch16-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Prove row independence by printing `all(g[i] is not g[j] ...)` on a 3x3 grid.",
                    "starter_code": "g = [[0] * 3 for _ in range(3)]\n",
                    "test_hint": "Check `g[0] is not g[1] and g[1] is not g[2]`.",
                    "solution": "g = [[0] * 3 for _ in range(3)]\nprint(g[0] is not g[1] and g[1] is not g[2])",
                }
            ],
            assessment_items=[
                {
                    "id": "ch16-t04-q1",
                    "type": "output",
                    "prompt": "What prints?\n```python\ng = [[0] * 2] * 3\ng[1][0] = 5\nprint(g)\n```",
                    "options": ["[[0, 0], [5, 0], [0, 0]]", "[[5, 0], [5, 0], [5, 0]]", "[[0, 0], [0, 5], [0, 0]]", "Error"],
                    "answer_index": 1,
                    "explanation": "All 3 rows are aliases to the exact same inner list.",
                }
            ],
        ),
        _unit(
            title="16.5 Hashing and hashable objects",
            summary="Know which objects are valid dictionary keys and set members — and why mutable containers fail with `TypeError: unhashable type`.",
            why_it_exists="A hashable object must have a **stable hash** for its entire lifetime so hash tables can relocate it accurately.",
            concept_paragraphs=[
                "Strings, ints, floats, bools, and tuples containing only hashable elements are hashable. Lists, dicts, and sets are NOT hashable. A tuple containing a list (`(1, [2])`) is also NOT hashable.",
            ],
            analogy="A library book's permanent call number — if its title/location kept changing, the catalog could never find it again.",
            syntax_variations=[
                {"label": "Hashable Keys", "code": "locations = {(10, 20), (30, 40)}\n# {[1, 2]: 'bad'} -> TypeError"},
            ],
            demos=[
                {
                    "title": "Testing hashability",
                    "code": "for obj in [42, \"hi\", (1, 2), (1, [2]), [1, 2]]:\n    try:\n        print(repr(obj), \"hashable:\", hash(obj) is not None)\n    except TypeError as e:\n        print(repr(obj), \"ERROR:\", e)",
                    "expected_output": "42 hashable: True\n'hi' hashable: True\n(1, 2) hashable: True\n(1, [2]) ERROR: unhashable type: 'list'\n[1, 2] ERROR: unhashable type: 'list'",
                    "line_by_line": [{"line": "(1, [2])", "explanation": "Even though the outer tuple is immutable, it contains an unhashable list."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch16-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Convert an unhashable anagram signature `[1, 0, 2, ...]` to a hashable dict key.",
                    "starter_code": "sig = [1, 0, 2]\n",
                    "hints": ["Wrap in `tuple(sig)`."],
                    "solution": "sig = [1, 0, 2]\nd = {tuple(sig): ['aac']}\nprint(d)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch16-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Store `visited` graph states containing a node and a set of collected keys using `frozenset`.",
                    "starter_code": "# (node, frozenset(keys))\n",
                    "test_hint": "`state = (0, frozenset(['k1']))`.",
                    "solution": "visited = {(0, frozenset(['k1']))}\nprint((0, frozenset(['k1'])) in visited)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch16-t05-q1",
                    "type": "concept",
                    "prompt": "Which tuple is NOT hashable?",
                    "options": ["(1, 2, 3)", "('a', (4, 5))", "(1, [2, 3])", "(1, frozenset([2]))"],
                    "answer_index": 2,
                    "explanation": "A tuple is hashable only when ALL of its elements are hashable.",
                }
            ],
        ),
        _unit(
            title="16.6 Why hashing matters",
            summary="Connect hash tables to O(1) average lookup/insert/delete and the invariant: equal objects must have equal hashes.",
            why_it_exists="Explains why `dict` and `set` turn O(n²) brute-force algorithms into O(n) solutions.",
            concept_paragraphs=[
                "Dicts and sets use hashing to locate buckets in **O(1) average time** (not guaranteed O(1) in adversarial worst cases). Fundamental rule: if `a == b`, then `hash(a) == hash(b)` MUST hold.",
            ],
            analogy="Instead of scanning every coat on a rack (`O(n)`), a claim ticket jumps straight to hook #hash(ticket) (`O(1)` avg).",
            syntax_variations=[
                {"label": "Invariant Check", "code": "assert (1 == 1.0) and (hash(1) == hash(1.0))"},
            ],
            demos=[
                {
                    "title": "Equal objects share the same hash",
                    "code": "print(1 == 1.0 == True)\nprint(hash(1), hash(1.0), hash(True))\nd = {1: \"int\"}\nd[1.0] = \"float\"\nprint(d)",
                    "expected_output": "True\n1 1 1\n{1: 'float'}",
                    "line_by_line": [{"line": "d[1.0] = 'float'", "explanation": "Overwrites key `1` because `1 == 1.0` and they have identical hashes!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch16-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Check `{True: 'a', 1: 'b', 1.0: 'c'}` and explain why it only has length 1.",
                    "starter_code": "d = {True: 'a', 1: 'b', 1.0: 'c'}\n",
                    "hints": ["`True == 1 == 1.0` with identical hashes."],
                    "solution": "d = {True: 'a', 1: 'b', 1.0: 'c'}\nprint(len(d), d)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch16-t06-i1",
                    "difficulty": "easy",
                    "prompt": "Solve 'contains duplicate' in O(n) average time using a `set`.",
                    "starter_code": "nums = [1, 2, 3, 1]\n",
                    "test_hint": "`len(set(nums)) < len(nums)`.",
                    "solution": "nums = [1, 2, 3, 1]\nprint(len(set(nums)) < len(nums))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch16-t06-q1",
                    "type": "concept",
                    "prompt": "If `a == b` in Python, what MUST be true about their hashes (assuming both are hashable)?",
                    "options": ["`hash(a) != hash(b)`", "`hash(a) == hash(b)`", "`hash(a) < hash(b)`", "No relationship required."],
                    "answer_index": 1,
                    "explanation": "Equal objects must always produce equal hash values.",
                }
            ],
        ),
    ],
    "py-ch17-sorting-performance": [
        _unit(
            title="17.1 Common operation costs (12 operations)",
            summary="Memorize typical CPython time complexities for lists, dicts, sets, deques, heaps, bisect, sorting, and string slicing.",
            why_it_exists="Prevents accidental O(n²) slowdowns (like `list.pop(0)` inside a loop or `x in list` inside a loop).",
            concept_paragraphs=[
                "You don't need to memorize every CPython internal detail — just the practical cost of the 12 everyday operations below.",
            ],
            analogy="Knowing approximate travel times (walk vs bike vs subway) before picking your route.",
            syntax_variations=[
                {"label": "Classic Trap -> Fix", "code": "# Slow: list.pop(0) is O(n)\n# Fast: deque.popleft() is O(1)"},
            ],
            tables=[
                {
                    "title": "Common Python Operation Costs (Complete 12-Row Handbook Table)",
                    "headers": ["Operation", "Typical time", "Important note"],
                    "rows": [
                        ["List indexing: items[i]", "O(1)", "Direct positional access."],
                        ["List append(x)", "O(1) amortised", "Occasional resize can take longer."],
                        ["List pop() at end", "O(1)", "Removing the final item."],
                        ["List insert(0, x) / pop(0)", "O(n)", "Other elements must shift."],
                        ["List membership: x in items", "O(n)", "Checks elements one by one."],
                        ["Dictionary lookup / set membership", "O(1) average", "Hash-table operation; worst case can be worse."],
                        ["Deque append/pop at either end", "O(1)", "Designed for efficient end operations."],
                        ["Heap push/pop", "O(log n)", "Maintains the heap property."],
                        ["Heap minimum lookup", "O(1)", "The minimum is at the root."],
                        ["Binary search in a sorted list", "O(log n)", "Finding a position; insertion into a list is still O(n)."],
                        ["Sorting", "O(n log n) worst case", "Python uses stable Timsort; already ordered data can be processed faster."],
                        ["String slicing of k characters", "O(k)", "Creates a new string containing the slice."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Choosing O(1) ops over hidden O(n) ops",
                    "code": "from collections import deque\nq = deque([1, 2, 3])\nq.popleft()        # O(1) instead of list.pop(0) O(n)\nlookup = {10, 20}\nprint(20 in lookup)  # O(1) avg instead of list scan O(n)",
                    "expected_output": "True",
                    "line_by_line": [{"line": "q.popleft()", "explanation": "Constant time regardless of queue length."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch17-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Identify why `bisect.insort(arr, x)` in a loop of `n` elements is `O(n²)` overall rather than `O(n log n)`.",
                    "starter_code": "# Binary search is O(log n), shifting elements is O(n)\n",
                    "hints": ["Each list insertion shifts up to O(n) elements."],
                    "solution": "# Searching takes O(log n), shifting takes O(n) per insert -> O(n^2) total.\nprint('Sort once at end for O(n log n)')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch17-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Replace an `O(n)` list-front pop loop with `collections.deque`.",
                    "starter_code": "from collections import deque\nitems = [1, 2, 3, 4]\n",
                    "test_hint": "Wrap in `deque(items)` and drain with `popleft()`.",
                    "solution": "from collections import deque\nq = deque([1, 2, 3, 4])\nwhile q:\n    print(q.popleft())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch17-t01-q1",
                    "type": "concept",
                    "prompt": "What is the typical time complexity of `list.pop(0)`?",
                    "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
                    "answer_index": 2,
                    "explanation": "Every remaining element must shift left by one slot -> O(n).",
                }
            ],
        ),
        _unit(
            title="17.2 Stable sorting and custom keys",
            summary="Use Python's stable **Timsort** (`O(n log n)` worst case) for multi-pass sorting and crisp `key=` functions.",
            why_it_exists="Stability lets you sort by secondary key first, then primary key — or simply pass a tuple key.",
            concept_paragraphs=[
                "Timsort excels on partially ordered real-world data and guarantees stability. Prefer `key=` over `cmp_to_key` whenever possible because `key` runs once per item.",
            ],
            analogy="Sorting students alphabetically first, then stably by grade: tied grades stay alphabetical!",
            syntax_variations=[
                {"label": "Two-pass Stable Sort", "code": "records.sort(key=lambda r: r[1])\nrecords.sort(key=lambda r: r[2], reverse=True)"},
            ],
            demos=[
                {
                    "title": "Department then marks descending",
                    "code": "records = [(\"Asha\", \"CSE\", 90), (\"Bala\", \"ECE\", 90), (\"Chen\", \"CSE\", 85)]\nrecords.sort(key=lambda item: item[1])\nrecords.sort(key=lambda item: item[2], reverse=True)\nprint(records)",
                    "expected_output": "[('Asha', 'CSE', 90), ('Bala', 'ECE', 90), ('Chen', 'CSE', 85)]",
                    "line_by_line": [{"line": "records.sort(...)", "explanation": "Equal mark `90` keeps `CSE` (Asha) ahead of `ECE` (Bala)."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch17-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Sort `records` by marks descending, breaking ties by department ascending in a single `key=`.",
                    "starter_code": "records = [('Asha', 'CSE', 90), ('Bala', 'ECE', 90), ('Chen', 'CSE', 85)]\n",
                    "hints": ["`key=lambda r: (-r[2], r[1])`."],
                    "solution": "records = [('Asha', 'CSE', 90), ('Bala', 'ECE', 90), ('Chen', 'CSE', 85)]\nprint(sorted(records, key=lambda r: (-r[2], r[1])))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch17-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Sort strings by length ascending, preserving input order for ties.",
                    "starter_code": "words = ['dog', 'hi', 'cat', 'ox']\n",
                    "test_hint": "`sorted(words, key=len)`.",
                    "solution": "words = ['dog', 'hi', 'cat', 'ox']\nprint(sorted(words, key=len))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch17-t02-q1",
                    "type": "concept",
                    "prompt": "Which sorting algorithm does CPython use for `sort()` and `sorted()`?",
                    "options": ["Bubble sort", "Quicksort", "Stable Timsort", "Radix sort"],
                    "answer_index": 2,
                    "explanation": "CPython uses stable Timsort (O(n log n) worst case, faster on nearly-sorted runs).",
                }
            ],
        ),
        _unit(
            title="17.3 String costs",
            summary="Remember slicing `s[a:b]` costs `O(k)` (creates a new copy) — pass indices instead of slicing recursively inside algorithms.",
            why_it_exists="Passing `s[1:]` in a recursive call silently turns an `O(n)` algorithm into `O(n²)` time and space!",
            concept_paragraphs=[
                "In interview solutions, pass `(i, j)` index pointers instead of slicing copies inside tight loops or recursion.",
            ],
            analogy="Pointing at page numbers (`i, j`) instead of photocopying the rest of the book on every recursive call.",
            syntax_variations=[
                {"label": "Indices vs Slicing", "code": "# Prefer: dfs(i + 1) instead of dfs(s[1:])"},
            ],
            demos=[
                {
                    "title": "O(n) recursive check with indices",
                    "code": "def is_pal(s, l=0, r=None):\n    if r is None: r = len(s) - 1\n    while l < r:\n        if s[l] != s[r]: return False\n        l += 1; r -= 1\n    return True\nprint(is_pal(\"racecar\"))",
                    "expected_output": "True",
                    "line_by_line": [{"line": "l += 1; r -= 1", "explanation": "O(1) extra space — zero substring copies!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch17-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Sum digits of a string without slicing inside the loop.",
                    "starter_code": "s = '12345'\n",
                    "hints": ["Iterate directly over `s`."],
                    "solution": "s = '12345'\nprint(sum(int(ch) for ch in s))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch17-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Join a list of 5 strings in one pass with `''.join()`.",
                    "starter_code": "parts = ['a', 'b', 'c', 'd', 'e']\n",
                    "test_hint": "`''.join(parts)`.",
                    "solution": "parts = ['a', 'b', 'c', 'd', 'e']\nprint(''.join(parts))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch17-t03-q1",
                    "type": "concept",
                    "prompt": "What is the time cost of slicing `k` characters from a string (`s[i:i+k]`)?",
                    "options": ["O(1)", "O(k)", "O(log k)", "O(n^2)"],
                    "answer_index": 1,
                    "explanation": "Slicing copies `k` characters into a brand-new string.",
                }
            ],
        ),
        _unit(
            title="17.4 Recursion and memory",
            summary="Account for call-stack frames (`O(depth)`) when analyzing space complexity and prefer iterative DFS/loops for very deep inputs.",
            why_it_exists="Candidates often forget stack space in recursion when asked for space complexity in interviews.",
            concept_paragraphs=[
                "Even if a recursive function creates zero lists, recursion depth `d` consumes `O(d)` stack memory and can hit `RecursionError` near ~1000 frames.",
            ],
            analogy="Every paused phone call placed on hold still consumes one desk slot until it finishes.",
            syntax_variations=[
                {"label": "Iterative alternative", "code": "acc = 1\nfor i in range(2, n + 1):\n    acc *= i"},
            ],
            demos=[
                {
                    "title": "Iterative factorial using O(1) space",
                    "code": "def fact_iter(n):\n    acc = 1\n    for i in range(2, n + 1):\n        acc *= i\n    return acc\nprint(fact_iter(5))",
                    "expected_output": "120",
                    "line_by_line": [{"line": "acc *= i", "explanation": "Constant O(1) memory with no recursion-limit risk."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch17-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Convert recursive `sum_to(n)` to an iterative `O(1)`-space loop.",
                    "starter_code": "def sum_to(n):\n    pass\n",
                    "hints": ["Accumulate `total += i` over `range(1, n + 1)`."],
                    "solution": "def sum_to(n):\n    total = 0\n    for i in range(1, n + 1): total += i\n    return total\nprint(sum_to(10))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch17-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Write iterative Fibonacci returning `fib(10)` in O(1) space.",
                    "starter_code": "a, b = 0, 1\n",
                    "test_hint": "Loop 10 times with `a, b = b, a + b`.",
                    "solution": "a, b = 0, 1\nfor _ in range(10): a, b = b, a + b\nprint(a)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch17-t04-q1",
                    "type": "concept",
                    "prompt": "What is the space complexity of simple recursive `factorial(n)` (assuming small `n`)?",
                    "options": ["O(1)", "O(n) due to call-stack frames", "O(n^2)", "O(log n)"],
                    "answer_index": 1,
                    "explanation": "Each active recursive call holds a stack frame (`n` frames deep).",
                }
            ],
        ),
        _unit(
            title="17.5 Integers and numeric size",
            summary="Leverage arbitrary-precision integers (no 64-bit overflow) while remembering huge-int arithmetic grows with bit length.",
            why_it_exists="Python protects you from overflow bugs, though multiplying million-digit integers is NOT O(1).",
            concept_paragraphs=[
                "For huge modular calculations, keep intermediate results reduced `% MOD` so numbers stay small and fast.",
            ],
            analogy="No ceiling on number size — though writing a 1,000-digit number takes longer than writing a 2-digit number.",
            syntax_variations=[
                {"label": "Keep intermediate values small", "code": "MOD = 10**9 + 7\nacc = (acc * x) % MOD"},
            ],
            demos=[
                {
                    "title": "Big integer factorial without overflow",
                    "code": "import math\nval = math.factorial(50)\nprint(len(str(val)), \"digits\")",
                    "expected_output": "65 digits",
                    "line_by_line": [{"line": "math.factorial(50)", "explanation": "Exact 65-digit integer with zero overflow."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch17-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Compute `50! % (10**9 + 7)` iteratively while taking `% MOD` every step.",
                    "starter_code": "MOD = 10**9 + 7\n",
                    "hints": ["`ans = (ans * i) % MOD`."],
                    "solution": "MOD = 10**9 + 7\nans = 1\nfor i in range(1, 51): ans = (ans * i) % MOD\nprint(ans)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch17-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Inspect `val.bit_length()` for `val = 1024`.",
                    "starter_code": "val = 1024\n",
                    "test_hint": "`(1024).bit_length()` is `11`.",
                    "solution": "print((1024).bit_length())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch17-t05-q1",
                    "type": "concept",
                    "prompt": "Why does keeping numbers reduced `% MOD` still matter in Python despite arbitrary-precision ints?",
                    "options": ["Python overflows at 64 bits.", "Arithmetic on huge multi-thousand-digit ints grows with bit length and slows down.", "`%` converts ints to floats.", "It doesn't matter at all."],
                    "answer_index": 1,
                    "explanation": "Arbitrary-precision math is not constant-time once integers grow very large.",
                }
            ],
        ),
        _unit(
            title="17.6 Fast input patterns",
            summary="Read high-volume competitive/stdin input efficiently with `sys.stdin.readline` and `sys.stdin.buffer.readline`.",
            why_it_exists="Avoids `input()` overhead on 10^5+ line stdin test suites.",
            concept_paragraphs=[
                "Strip trailing newlines with `.strip()`. For massive byte streams, `sys.stdin.buffer.readline().split()` avoids decoding overhead.",
            ],
            analogy="Bulk freight loading instead of handing over one letter at a time through a prompt window.",
            syntax_variations=[
                {"label": "Handbook Fast I/O", "code": "import sys\nline = sys.stdin.readline().strip()\nnumbers = list(map(int, sys.stdin.readline().split()))\n# data = sys.stdin.buffer.readline().split()"},
            ],
            demos=[
                {
                    "title": "Simulating fast stdin parsing with io.StringIO",
                    "code": "import io\nfake_stdin = io.StringIO(\"10 20 30 40\\n\")\nnums = list(map(int, fake_stdin.readline().split()))\nprint(nums, sum(nums))",
                    "expected_output": "[10, 20, 30, 40] 100",
                    "line_by_line": [{"line": "readline().split()", "explanation": "Splits on whitespace and ignores trailing newline."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch17-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Parse two lines `'3\\n4 5 6\\n'` from `io.StringIO` into `n` and `nums`.",
                    "starter_code": "import io\ns = io.StringIO('3\\n4 5 6\\n')\n",
                    "hints": ["Call `s.readline()` twice."],
                    "solution": "import io\ns = io.StringIO('3\\n4 5 6\\n')\nn = int(s.readline())\nnums = list(map(int, s.readline().split()))\nprint(n, nums)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch17-t06-i1",
                    "difficulty": "easy",
                    "prompt": "Parse all whitespace-separated ints across multiple lines using `s.read().split()`.",
                    "starter_code": "import io\ns = io.StringIO('1 2\\n3 4 5\\n')\n",
                    "test_hint": "`list(map(int, s.read().split()))`.",
                    "solution": "import io\ns = io.StringIO('1 2\\n3 4 5\\n')\nprint(list(map(int, s.read().split())))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch17-t06-q1",
                    "type": "concept",
                    "prompt": "Which pattern is recommended in the handbook for very large high-volume stdin?",
                    "options": ["Nested `input()` loops", "`sys.stdin.buffer.readline()`", "`eval(input())`", "`json.load()`"],
                    "answer_index": 1,
                    "explanation": "Reading raw bytes from `sys.stdin.buffer` reduces per-line overhead.",
                }
            ],
        ),
    ],
    "py-ch18-testing-debugging": [
        _unit(
            title="18.1 Print debugging and reading tracebacks",
            summary="Read tracebacks from the **bottom up**, inspect suspicious values with `print(repr(v))`, and shrink failing inputs to minimal reproductions.",
            why_it_exists="Fast, calm debugging separates confident engineers from trial-and-error guessers.",
            concept_paragraphs=[
                "1. Read the **last line** of a traceback first: it names the exception and error message.",
                "2. Walk upward through stack frames to find the exact call site in your code.",
                "3. Print `repr(value)` when whitespace or invisible characters might be hiding bugs.",
                "4. Reduce failing test cases to the smallest input that still fails.",
            ],
            analogy="Reading a traceback bottom-up is reading the diagnosis at the end of a lab report before inspecting the timeline.",
            syntax_variations=[
                {"label": "Debug Print", "code": "print(f'DEBUG value={value!r} type={type(value).__name__}')"},
            ],
            demos=[
                {
                    "title": "Using repr() to spot trailing whitespace",
                    "code": "expected = \"ok\"\nactual = \"ok \"\nprint(\"equal?\", expected == actual)\nprint(\"plain:\", actual)\nprint(\"repr:\", repr(actual))",
                    "expected_output": "equal? False\nplain: ok \nrepr: 'ok '",
                    "line_by_line": [{"line": "repr(actual)", "explanation": "Immediately exposes the sneaky trailing space!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch18-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Print both `repr()` and `type()` for `x = '42 '`.",
                    "starter_code": "x = '42 '\n",
                    "hints": ["Use `f'{x!r} ({type(x).__name__})'`."],
                    "solution": "x = '42 '\nprint(f'{x!r} ({type(x).__name__})')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch18-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Spot the bug in `actual = '5'` vs `expected = 5` using `repr()`.",
                    "starter_code": "actual, expected = '5', 5\n",
                    "test_hint": "Compare `repr(actual)` and `repr(expected)`.",
                    "solution": "actual, expected = '5', 5\nprint(repr(actual), 'vs', repr(expected))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch18-t01-q1",
                    "type": "concept",
                    "prompt": "Which line of a Python traceback should you normally read FIRST?",
                    "options": ["The very first line", "The last line (names the exception and message)", "Always line 3", "Skip the message and re-run"],
                    "answer_index": 1,
                    "explanation": "The last line states the exact exception class and error description.",
                }
            ],
        ),
        _unit(
            title="18.2 assert",
            summary="Verify internal developer assumptions with `assert` — never use it to validate untrusted user input.",
            why_it_exists="Python can strip `assert` statements completely when run with optimization flags (`python -O`).",
            concept_paragraphs=[
                "Use `assert condition, 'message'` for internal invariants during development. Use `if ...: raise ValueError(...)` for checks that must ALWAYS run.",
            ],
            analogy="Scaffolding used while constructing a building — not the permanent guardrail on the finished balcony.",
            syntax_variations=[
                {"label": "Internal Assumption", "code": "assert len(values) > 0, 'values should not be empty'"},
            ],
            demos=[
                {
                    "title": "assert in average()",
                    "code": "def average(values):\n    assert len(values) > 0, \"values should not be empty\"\n    return sum(values) / len(values)\nprint(average([10, 20, 30]))",
                    "expected_output": "20.0",
                    "line_by_line": [{"line": "assert ...", "explanation": "Raises `AssertionError` with message if violated (when not optimized with `-O`)."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch18-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Replace an `assert` input validation on `withdraw` with an explicit `raise ValueError(...)`.",
                    "starter_code": "def withdraw(bal, amt):\n    assert amt <= bal\n    return bal - amt\n",
                    "hints": ["Use `if amt > bal: raise ValueError('Insufficient funds')`."],
                    "solution": "def withdraw(bal, amt):\n    if amt > bal: raise ValueError('Insufficient funds')\n    return bal - amt\nprint(withdraw(100, 40))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch18-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Write two quick sanity `assert` checks verifying `sorted([3, 1, 2]) == [1, 2, 3]`.",
                    "starter_code": "# quick sanity assertions\n",
                    "test_hint": "Include an empty-list edge case too.",
                    "solution": "assert sorted([3, 1, 2]) == [1, 2, 3]\nassert sorted([]) == []\nprint('All assertions passed')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch18-t02-q1",
                    "type": "concept",
                    "prompt": "Why should `assert` NOT be used to validate untrusted user input or security checks?",
                    "options": ["It runs only on Windows.", "Assertions can be disabled with Python optimization (`-O`).", "It always raises `KeyError`.", "It mutates arguments."],
                    "answer_index": 1,
                    "explanation": "`python -O` strips all `assert` statements completely.",
                }
            ],
        ),
        _unit(
            title="18.3 A tiny unittest example",
            summary="Structure repeatable automated tests using Python's built-in `unittest` module.",
            why_it_exists="Tests give you confidence to refactor and prove edge cases stay fixed forever.",
            concept_paragraphs=[
                "Subclass `unittest.TestCase`, prefix test methods with `test_`, and call assertions like `self.assertEqual(actual, expected)`.",
            ],
            analogy="An automated safety inspector checking every edge case every time you change your code.",
            syntax_variations=[
                {"label": "unittest.TestCase", "code": "import unittest\nclass TestAdd(unittest.TestCase):\n    def test_positive(self): self.assertEqual(add(2, 3), 5)"},
            ],
            demos=[
                {
                    "title": "Running unittest suite cleanly",
                    "code": "import unittest\n\ndef add(a, b):\n    return a + b\n\nclass TestAdd(unittest.TestCase):\n    def test_positive_numbers(self):\n        self.assertEqual(add(2, 3), 5)\n    def test_negative_number(self):\n        self.assertEqual(add(-2, 2), 0)\n\nsuite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAdd)\nres = unittest.TextTestRunner(verbosity=0).run(suite)\nprint(\"Passed:\", res.wasSuccessful(), \"Tests:\", res.testsRun)",
                    "expected_output": "Passed: True Tests: 2",
                    "line_by_line": [{"line": "self.assertEqual(add(-2, 2), 0)", "explanation": "Verifies negative input edge case automatically."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch18-t03-g1",
                    "difficulty": "medium",
                    "prompt": "Add a test checking `self.assertRaises(ValueError, ...)` for invalid input.",
                    "starter_code": "import unittest\ndef parse_pos(x):\n    if x < 0: raise ValueError('neg')\n    return x\n",
                    "hints": ["Use `with self.assertRaises(ValueError): parse_pos(-1)`."],
                    "solution": "import unittest\ndef parse_pos(x):\n    if x < 0: raise ValueError('neg')\n    return x\nclass T(unittest.TestCase):\n    def test_neg(self):\n        with self.assertRaises(ValueError):\n            parse_pos(-1)\nsuite = unittest.defaultTestLoader.loadTestsFromTestCase(T)\nprint(unittest.TextTestRunner(verbosity=0).run(suite).wasSuccessful())",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch18-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Write 3 edge-case tests for `max_item(xs)` covering empty, single-element, and negative numbers.",
                    "starter_code": "def max_item(xs): return max(xs)\n",
                    "test_hint": "Empty raises `ValueError`.",
                    "solution": "import unittest\ndef max_item(xs): return max(xs)\nclass TestMax(unittest.TestCase):\n    def test_single(self): self.assertEqual(max_item([7]), 7)\n    def test_neg(self): self.assertEqual(max_item([-5, -1]), -1)\n    def test_empty(self):\n        with self.assertRaises(ValueError): max_item([])\nprint(unittest.TextTestRunner(verbosity=0).run(unittest.defaultTestLoader.loadTestsFromTestCase(TestMax)).wasSuccessful())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch18-t03-q1",
                    "type": "concept",
                    "prompt": "Which prefix must test method names start with inside `unittest.TestCase` to be auto-discovered?",
                    "options": ["check_", "verify_", "test_", "run_"],
                    "answer_index": 2,
                    "explanation": "`unittest` discovers methods starting with `test_`.",
                }
            ],
            official_links=[{"label": "unittest docs", "url": "https://docs.python.org/3/library/unittest.html"}],
        ),
        _unit(
            title="18.4 Good habits",
            summary="Adopt clean engineering habits: descriptive names, focused functions, boundary validation, edge-case testing, venvs, and linters/formatters.",
            why_it_exists="Clean, readable code wins code reviews and technical interviews over clever unreadable one-liners.",
            concept_paragraphs=[
                "Checklist of handbook engineering habits:",
                "1. Use descriptive names outside short local loops. 2. Keep functions focused; avoid unnecessary global state. 3. Validate inputs at boundaries. 4. Prefer simple readable code over clever one-liners. 5. Test empty, single-item, duplicate, negative, and unexpected-type inputs. 6. Use virtual environments, formatters, and linters.",
            ],
            analogy="Keeping a surgical tray clean and labeled so you never waste brainpower hunting for bugs.",
            syntax_variations=[
                {"label": "Edge-case test inputs", "code": "cases = [[], [5], [2, 2], [-3, -1], [0]]"},
            ],
            demos=[
                {
                    "title": "Clean focused function vs cryptic one-liner",
                    "code": "def first_unique_char(text: str) -> int:\n    from collections import Counter\n    counts = Counter(text)\n    for idx, ch in enumerate(text):\n        if counts[ch] == 1:\n            return idx\n    return -1\nprint(first_unique_char(\"leetcode\"), first_unique_char(\"aabb\"))",
                    "expected_output": "0 -1",
                    "line_by_line": [{"line": "return -1", "explanation": "Clean explicit fallback when no unique character exists."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch18-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Rename cryptic variables `f(x)` to clear intent-revealing names.",
                    "starter_code": "def f(x):\n    return [a for a in x if a > 0]\n",
                    "hints": ["Try `filter_positive(numbers)`."],
                    "solution": "def filter_positive(numbers: list[int]) -> list[int]:\n    return [n for n in numbers if n > 0]\nprint(filter_positive([-1, 0, 3]))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch18-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Test `filter_positive` on empty, all-negative, single-item, and mixed inputs.",
                    "starter_code": "def filter_positive(xs): return [x for x in xs if x > 0]\n",
                    "test_hint": "Assert all 4 cases pass.",
                    "solution": "def filter_positive(xs): return [x for x in xs if x > 0]\nfor inp, exp in [([], []), ([-2, -1], []), ([5], [5]), ([-1, 2, 0, 3], [2, 3])]:\n    assert filter_positive(inp) == exp\nprint('Edge cases passed')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch18-t04-q1",
                    "type": "concept",
                    "prompt": "Which of the following is the best practice in interviews and production Python?",
                    "options": ["Prefer clever nested one-liners.", "Prefer simple, readable code with boundary validation and edge-case tests.", "Use global variables to avoid passing parameters.", "Skip testing empty and negative inputs."],
                    "answer_index": 1,
                    "explanation": "Clarity, focused functions, and edge-case testing beat cleverness every time.",
                }
            ],
        ),
    ],
    "py-ch19-checklist-projects": [
        _unit(
            title="Mastery checklist verification",
            summary="Verify all 33 canonical competencies across Language Foundations, Control Flow & Strings, Collections & Functions, OOP & Errors, Python Features & Libraries, and Runtime Behaviour.",
            why_it_exists="A topic is not mastered merely because the code looked familiar — confirm you can explain it and write a small version from memory.",
            concept_paragraphs=[
                "Use the Checklist tab in Python Mastery Academy to audit all 6 handbook competency groups. As you pass chapter assessments, items gain evidence verification.",
            ],
            analogy="A pre-flight checklist before stepping into full DSA interview rounds.",
            syntax_variations=[
                {"label": "Handbook Learning Loop", "code": "Read -> Run -> Modify -> Write from memory -> Explain"},
            ],
            requires_coding_evidence=False,
            assessment_items=[
                {
                    "id": "ch19-t01-q1",
                    "type": "concept",
                    "prompt": "According to the handbook, when is a Python topic truly mastered?",
                    "options": [
                        "After skimming the explanation once.",
                        "When you can explain it and write a small working example independently.",
                        "After copying a sample solution.",
                        "After asking an AI for a summary.",
                    ],
                    "answer_index": 1,
                    "explanation": "Genuine mastery requires independent recall, execution, and explanation.",
                }
            ],
        ),
        _unit(
            title="6 handbook mini-projects",
            summary="Apply everything across all 6 canonical capstone projects: Student marks manager, Expense tracker, Bank account model, Text analyser, Iterator & generator practice, and Small testable utility package.",
            why_it_exists="Projects tie isolated syntax chapters together into real end-to-end programs.",
            concept_paragraphs=[
                "Open the **6 Mini-Projects** tab in Python Mastery Academy to inspect requirements, starter code, and reference implementations, and save your own solutions directly to SQLite.",
            ],
            analogy="Moving from practicing individual piano scales to performing complete pieces.",
            syntax_variations=[
                {"label": "All 6 Projects", "code": "1. Student marks manager\n2. Expense tracker (JSON)\n3. Bank account model (OOP + custom exceptions)\n4. Text analyser (Counter + files)\n5. Iterator & generator practice\n6. Small testable utility package (unittest + typing)"},
            ],
            requires_coding_evidence=False,
            assessment_items=[
                {
                    "id": "ch19-t02-q1",
                    "type": "concept",
                    "prompt": "Which mini-project specifically combines OOP, `@property`, and custom exceptions?",
                    "options": ["Text analyser", "Bank account model", "Student marks manager", "Expense tracker"],
                    "answer_index": 1,
                    "explanation": "The Bank account model practices classes, properties, instance state, and custom exceptions.",
                }
            ],
        ),
        _unit(
            title="Appendix: quick Python module index",
            summary="Fast lookup matrix of which standard-library tool to reach for during coding and interviews.",
            why_it_exists="Instant recall speeds up problem-solving under interview time pressure.",
            concept_paragraphs=["Keep this quick index handy whenever choosing a standard-library tool."],
            analogy="A wall chart above your workbench.",
            syntax_variations=[{"label": "Quick Reach", "code": "Counting -> Counter\nGrouping -> defaultdict\nQueue/BFS -> deque\nPriority Queue -> heapq\nBinary Search -> bisect\nMemoization -> functools.cache"}],
            tables=[
                {
                    "title": "Appendix — Quick Python Module Index (Handbook Table)",
                    "headers": ["Module", "Remember these tools", "Typical reason to use it"],
                    "rows": [[r["module"], r["tools"], r["reason"]] for r in APPENDIX_INDEX],
                }
            ],
            requires_coding_evidence=False,
            assessment_items=[
                {
                    "id": "ch19-t03-q1",
                    "type": "concept",
                    "prompt": "Which module provides `bisect_left` and `insort`?",
                    "options": ["heapq", "bisect", "itertools", "collections"],
                    "answer_index": 1,
                    "explanation": "`bisect` handles binary search insertion positions in sorted lists.",
                }
            ],
        ),
        _unit(
            title="Official Python documentation references",
            summary="All 14 canonical official Python 3 documentation links curated in the handbook.",
            why_it_exists="Use official docs whenever you need exact signatures, edge cases, or version-specific guarantees.",
            concept_paragraphs=["Always verify edge-case guarantees straight against the official Python 3 documentation."],
            analogy="The authoritative owner's manual from the manufacturer.",
            syntax_variations=[{"label": "Docs First", "code": "# Verify signatures & version details at https://docs.python.org/3/"}],
            official_links=OFFICIAL_DOCS_LINKS,
            requires_coding_evidence=False,
            assessment_items=[
                {
                    "id": "ch19-t04-q1",
                    "type": "concept",
                    "prompt": "Where should you look for exact Python signatures and version-specific behaviour?",
                    "options": ["Random blog comments", "Official Python 3 documentation (docs.python.org/3)", "Guessing from memory", "Unverified forum snippets"],
                    "answer_index": 1,
                    "explanation": "docs.python.org/3 is the canonical specification.",
                }
            ],
        ),
    ],
}
