"""Canonical Python Handbook Lessons — Part 2: Chapters 6 to 8."""

from __future__ import annotations

from app.content.python.part1_foundations import _unit

CHAPTERS_6_TO_8: dict[str, list[dict]] = {
    "py-ch06-collections": [
        _unit(
            title="6.1 Lists (and sort() vs sorted())",
            summary="Master Python's ordered mutable sequence, all key list methods, and the difference between in-place `sort()` and new-list `sorted()`.",
            why_it_exists="Lists are the workhorse dynamic array for ordered, changeable data in everyday Python and DSA.",
            concept_paragraphs=[
                "A `list` is ordered, mutable, allows duplicates, and can hold mixed types (though consistent element types are easiest to reason about).",
                "CRITICAL distinction: `values.sort()` sorts **in place and returns `None`**. `sorted(values)` returns a **new sorted list** and leaves the original untouched.",
            ],
            analogy="Think of a numbered shelf where you can add/remove items at the end easily, or rearrange books directly (`sort()`) vs copying them onto a second sorted shelf (`sorted()`).",
            syntax_variations=[
                {"label": "sort() vs sorted()", "code": "new_values = sorted(values)  # returns new list\nvalues.sort()                # mutates in place, returns None"},
            ],
            tables=[
                {
                    "title": "List Methods & Operations (Handbook Table)",
                    "headers": ["List method / operation", "What it does"],
                    "rows": [
                        ["append(x)", "Adds x as one item at the end."],
                        ["extend(iterable)", "Adds each item from an iterable."],
                        ["insert(i, x)", "Inserts x before index i."],
                        ["remove(x)", "Removes the first matching value; ValueError if absent."],
                        ["pop([i])", "Removes and returns item at i; defaults to the last item."],
                        ["clear()", "Removes all items."],
                        ["index(x), count(x)", "Find first position; count occurrences."],
                        ["sort(key=None, reverse=False)", "Sorts the list in place."],
                        ["reverse()", "Reverses the list in place."],
                        ["copy()", "Creates a shallow copy."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Mutating list methods + sort vs sorted",
                    "code": "scores = [75, 88, 92]\nscores.append(95)\nscores.extend([80, 84])\nscores.insert(1, 78)\nlast = scores.pop()\nscores.remove(88)\nscores.sort()\nprint(scores, \"popped:\", last)",
                    "expected_output": "[75, 78, 80, 92, 95] popped: 84",
                    "line_by_line": [
                        {"line": "scores.extend([80, 84])", "explanation": "Unpacks iterable elements individually (unlike `append([80, 84])` which nests a list)."},
                        {"line": "scores.sort()", "explanation": "Sorts in place; returns `None`."},
                    ],
                }
            ],
            common_mistakes=[
                {
                    "title": "Assigning the result of `list.sort()`",
                    "wrong": "ordered = nums.sort()  # ordered is None!",
                    "right": "ordered = sorted(nums)  # or call nums.sort() on its own line",
                    "explanation": "In-place mutators like `sort()` and `reverse()` return `None` in Python.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch06-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Given `nums = [4, 1, 3]`, create `asc = sorted(nums)` and confirm `nums` stays `[4, 1, 3]`.",
                    "starter_code": "nums = [4, 1, 3]\n",
                    "hints": ["Use `sorted(nums)` instead of `nums.sort()`."],
                    "solution": "nums = [4, 1, 3]\nasc = sorted(nums)\nprint(asc, nums)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch06-t01-i1",
                    "difficulty": "medium",
                    "prompt": "Contrast `a.append([3, 4])` vs `b.extend([3, 4])` starting from `[1, 2]`.",
                    "starter_code": "a = [1, 2]\nb = [1, 2]\n",
                    "test_hint": "`len(a)` will be 3, `len(b)` will be 4.",
                    "solution": "a = [1, 2]\nb = [1, 2]\na.append([3, 4])\nb.extend([3, 4])\nprint(a, b)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch06-t01-q1",
                    "type": "output",
                    "prompt": "What does `print([3, 1, 2].sort())` print?",
                    "options": ["[1, 2, 3]", "None", "[3, 1, 2]", "TypeError"],
                    "answer_index": 1,
                    "explanation": "`list.sort()` sorts in place and returns `None`.",
                }
            ],
        ),
        _unit(
            title="6.2 Tuples",
            summary="Use immutable fixed-structure sequences, single-item trailing commas, unpacking, and hashable keys.",
            why_it_exists="Tuples model fixed records (coordinates, `(row, col)` grid keys) and prevent accidental structural changes.",
            concept_paragraphs=[
                "A tuple is ordered and immutable. A **single-item tuple requires a trailing comma**: `(5,)` is a tuple; `(5)` is just the integer `5`.",
                "Tuple methods are deliberately minimal: `count(value)` and `index(value)`. Note: while a tuple itself cannot be reassigned slot-by-slot, a **mutable object inside a tuple** (like a list) can still mutate.",
            ],
            analogy="Think of a tuple as a sealed envelope containing fixed slots: you can't swap the slots, though if a slot holds a notebook, you can still write inside that notebook.",
            syntax_variations=[
                {"label": "Tuple & Unpacking", "code": "point = (10, 20)\nsingle = (5,)\nx, y = point"},
            ],
            demos=[
                {
                    "title": "Tuple unpacking & single-item trap",
                    "code": "point = (10, 20)\nsingle_item = (5,)\nnot_a_tuple = (5)\nprint(type(single_item), type(not_a_tuple))\nperson = (\"Asha\", 19, \"CSE\")\nname, age, department = person\nprint(name, age, department)",
                    "expected_output": "<class 'tuple'> <class 'int'>\nAsha 19 CSE",
                    "line_by_line": [{"line": "single_item = (5,)", "explanation": "The comma — not the parentheses — creates the tuple."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch06-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Swap `a = 10` and `b = 20` in one line using tuple packing/unpacking.",
                    "starter_code": "a, b = 10, 20\n",
                    "hints": ["`a, b = b, a`."],
                    "solution": "a, b = 10, 20\na, b = b, a\nprint(a, b)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch06-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Unpack `('Ravi', 21, 'ECE', 9.1)` capturing the name and remaining fields with `*rest`.",
                    "starter_code": "rec = ('Ravi', 21, 'ECE', 9.1)\n",
                    "test_hint": "`name, *rest = rec`.",
                    "solution": "rec = ('Ravi', 21, 'ECE', 9.1)\nname, *rest = rec\nprint(name, rest)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch06-t02-q1",
                    "type": "output",
                    "prompt": "What is `type((42))`?",
                    "options": ["tuple", "int", "list", "SyntaxError"],
                    "answer_index": 1,
                    "explanation": "Without a trailing comma `(42,)`, parentheses just group the integer `42`.",
                }
            ],
        ),
        _unit(
            title="6.3 Dictionaries",
            summary="Map unique hashable keys to values with O(1) average lookup and master all essential dict methods.",
            why_it_exists="Dictionaries power frequency maps, caching, grouping, JSON records, and Two-Sum-style O(n) interview solutions.",
            concept_paragraphs=[
                "Keys must be **hashable** (immutable types like `str`, `int`, tuples of hashables). Insertion order is preserved in modern Python (3.7+).",
                "Prefer `.get(key, default)` to avoid `KeyError` when a key may be missing.",
            ],
            analogy="A real dictionary jumps straight to the word entry without reading every page from A to Z.",
            syntax_variations=[
                {"label": "Safe Lookup & Iteration", "code": "student.get('email', 'not supplied')\nfor k, v in student.items(): ..."},
            ],
            tables=[
                {
                    "title": "Dictionary Methods (Handbook Table)",
                    "headers": ["Dictionary method", "Purpose"],
                    "rows": [
                        ["get(key, default=None)", "Return a value or a default without raising KeyError."],
                        ["keys(), values(), items()", "View keys, values or key/value pairs."],
                        ["update(other)", "Add or overwrite entries from another mapping or iterable."],
                        ["setdefault(key, default)", "Return existing value; otherwise insert and return default."],
                        ["pop(key[, default])", "Remove a key and return its value."],
                        ["popitem()", "Remove and return the most recently inserted item."],
                        ["clear()", "Remove all entries."],
                        ["copy()", "Create a shallow copy."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Building and iterating a dict",
                    "code": "student = {\"name\": \"Asha\", \"year\": 2}\nstudent[\"cgpa\"] = 8.9\nstudent[\"year\"] = 3\nprint(student.get(\"email\", \"not supplied\"))\nfor key, value in student.items():\n    print(key, \"->\", value)",
                    "expected_output": "not supplied\nname -> Asha\nyear -> 3\ncgpa -> 8.9",
                    "line_by_line": [{"line": "student.get('email', 'not supplied')", "explanation": "Returns fallback without raising KeyError."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch06-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Count character occurrences in `'banana'` using a plain dict and `.get()`.",
                    "starter_code": "counts = {}\nfor ch in 'banana':\n    pass\n",
                    "hints": ["`counts[ch] = counts.get(ch, 0) + 1`."],
                    "solution": "counts = {}\nfor ch in 'banana':\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch06-t03-i1",
                    "difficulty": "medium",
                    "prompt": "Merge `defaults = {'theme': 'dark', 'font': 14}` with `override = {'font': 16}` without mutating `defaults`.",
                    "starter_code": "defaults = {'theme': 'dark', 'font': 14}\noverride = {'font': 16}\n",
                    "test_hint": "Use `defaults | override` or `{**defaults, **override}`.",
                    "solution": "defaults = {'theme': 'dark', 'font': 14}\noverride = {'font': 16}\nmerged = defaults | override\nprint(merged, defaults)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch06-t03-q1",
                    "type": "concept",
                    "prompt": "Which of these can NOT be a dictionary key?",
                    "options": ["'hello'", "(1, 2)", "[1, 2]", "42"],
                    "answer_index": 2,
                    "explanation": "Lists are mutable and unhashable, so they cannot be dict keys.",
                }
            ],
        ),
        _unit(
            title="6.4 Sets",
            summary="Deduplicate values, test membership in O(1) average time, and compute union/intersection/difference/symmetric difference.",
            why_it_exists="Sets turn expensive `O(n)` list membership checks into `O(1)` average lookups and make mathematical set operations one-liners.",
            concept_paragraphs=[
                "An **empty set is `set()`**, because `{}` creates an empty **dictionary**!",
                "Use `discard(x)` when you want safe removal without risking `KeyError`; use `remove(x)` when a missing item is an error.",
            ],
            analogy="A bag of unique wristbands — dropping a duplicate wristband in does nothing.",
            syntax_variations=[
                {"label": "Set Algebra", "code": "left | right   # union\nleft & right   # intersection\nleft - right   # difference\nleft ^ right   # symmetric difference"},
            ],
            tables=[
                {
                    "title": "Set Methods & Operators (Handbook Table)",
                    "headers": ["Set method / operator", "Purpose"],
                    "rows": [
                        ["add(x), update(iterable)", "Add one item or many items."],
                        ["remove(x), discard(x)", "Remove; remove raises KeyError if missing, discard does not."],
                        ["pop(), clear()", "Remove an arbitrary item; remove everything."],
                        ["union() or |", "Items present in either set."],
                        ["intersection() or &", "Items present in both."],
                        ["difference() or -", "Items in the left set but not the right."],
                        ["symmetric_difference() or ^", "Items present in exactly one set."],
                        ["issubset(), issuperset(), isdisjoint()", "Test set relationships."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Set operations",
                    "code": "left = {1, 2, 3}\nright = {3, 4, 5}\nprint(left | right)\nprint(left & right)\nprint(left - right)\nprint(left ^ right)",
                    "expected_output": "{1, 2, 3, 4, 5}\n{3}\n{1, 2}\n{1, 2, 4, 5}",
                    "line_by_line": [{"line": "left ^ right", "explanation": "Symmetric difference: items in either set but NOT both."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch06-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Find elements present in both `a = [1, 2, 3, 4]` and `b = [3, 4, 5, 6]` using sets.",
                    "starter_code": "a = [1, 2, 3, 4]\nb = [3, 4, 5, 6]\n",
                    "hints": ["`set(a) & set(b)`."],
                    "solution": "a = [1, 2, 3, 4]\nb = [3, 4, 5, 6]\nprint(set(a) & set(b))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch06-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Safely create an empty set, add `'py'`, discard `'missing'` without raising an error, and print it.",
                    "starter_code": "# use set(), not {}\n",
                    "test_hint": "`s = set()`.",
                    "solution": "s = set()\ns.add('py')\ns.discard('missing')\nprint(s)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch06-t04-q1",
                    "type": "output",
                    "prompt": "What is `type({})`?",
                    "options": ["set", "dict", "frozenset", "tuple"],
                    "answer_index": 1,
                    "explanation": "`{}` is an empty dictionary. Use `set()` for an empty set.",
                }
            ],
        ),
        _unit(
            title="6.5 Choosing a collection",
            summary="Pick confidently between `list`, `tuple`, `dict`, and `set` based on ordering, mutability, uniqueness, and lookup needs.",
            why_it_exists="Choosing the right container upfront simplifies code AND fixes performance bottlenecks before you even write an algorithm.",
            concept_paragraphs=[
                "Ask three questions: Do I need order & duplicates? Do I need to map keys to values? Do I need uniqueness & fast membership?",
            ],
            analogy="Pick the right container like picking luggage: a flexible duffel (`list`), a locked briefcase (`tuple`), a labeled filing cabinet (`dict`), or a unique stamp album (`set`).",
            syntax_variations=[
                {"label": "Decision Quick Check", "code": "ordered + mutable -> list\nfixed record -> tuple\nkey -> value -> dict\nunique / fast `in` -> set"},
            ],
            tables=[
                {
                    "title": "Choosing a Collection (Handbook Table)",
                    "headers": ["Need", "Usually choose", "Reason"],
                    "rows": [
                        ["Ordered, changeable sequence", "list", "Indexing, iteration, duplicates and in-place updates."],
                        ["Fixed record / immutable sequence", "tuple", "The sequence itself cannot be modified."],
                        ["Key-to-value mapping", "dict", "Retrieve values by unique keys."],
                        ["Unique items / fast membership", "set", "Duplicates are removed; average membership is efficient."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Right tool for the job",
                    "code": "seen = set()           # fast duplicate detection\nuser_role = {}         # key -> value lookup\ncoord = (10, 20)       # immutable record / dict key\nhistory = []           # ordered log of events\nseen.add(coord)\nuser_role[coord] = \"spawn\"\nhistory.append(coord)\nprint(seen, user_role, history)",
                    "expected_output": "{(10, 20)} {(10, 20): 'spawn'} [(10, 20)]",
                    "line_by_line": [{"line": "user_role[coord] = 'spawn'", "explanation": "Because `coord` is a tuple of ints, it is hashable and valid as a dict key and set member."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch06-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Pick the best collection to track unique visited grid coordinates `(r, c)` and check membership quickly.",
                    "starter_code": "visited = None  # replace with best collection\n",
                    "hints": ["Use `set()` storing `(r, c)` tuples."],
                    "solution": "visited = set()\nvisited.add((0, 0))\nprint((0, 0) in visited)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch06-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Explain in a comment and demo why a `set` beats a `list` when checking membership inside a loop over 100,000 items.",
                    "starter_code": "# demo membership check\n",
                    "test_hint": "Set lookup is O(1) average; list scan is O(n).",
                    "solution": "allowed = set(range(1000))\nprint(500 in allowed)  # O(1) average lookup",
                }
            ],
            assessment_items=[
                {
                    "id": "ch06-t05-q1",
                    "type": "concept",
                    "prompt": "You need to map student IDs to student grades. Which collection is best?",
                    "options": ["list", "tuple", "dict", "set"],
                    "answer_index": 2,
                    "explanation": "A `dict` maps unique keys (student IDs) to values (grades) in O(1) average time.",
                }
            ],
        ),
    ],
    "py-ch07-functions-recursion": [
        _unit(
            title="7.1 Define, call and return",
            summary="Separate parameters from arguments and never confuse `print()` (display) with `return` (send value back).",
            why_it_exists="Reusable functions turn tangled scripts into testable, modular building blocks.",
            concept_paragraphs=[
                "Parameters are the names in the `def` signature; arguments are the actual values passed when calling the function.",
                "A function without an explicit `return` implicitly returns `None`. `print()` writes to output — it does NOT hand a value back to the caller.",
            ],
            analogy="`print()` reads the answer aloud across the room; `return` hands you the written check so you can deposit it or pass it onward.",
            syntax_variations=[
                {"label": "Return vs Print", "code": "def add_and_return(a, b):\n    return a + b"},
            ],
            demos=[
                {
                    "title": "Compare print vs return",
                    "code": "def add_and_print(a, b):\n    print(a + b)\n\ndef add_and_return(a, b):\n    return a + b\n\nx = add_and_print(2, 3)\ny = add_and_return(2, 3)\nprint(\"x:\", x, \"y:\", y)",
                    "expected_output": "5\nx: None y: 5",
                    "line_by_line": [{"line": "x = add_and_print(2, 3)", "explanation": "Displays 5, returns `None` -> `x` is `None`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Write `calculate_total(price, quantity)` that returns `price * quantity` and print the result for `(49.5, 3)`.",
                    "starter_code": "def calculate_total(price, quantity):\n    pass\n",
                    "hints": ["Use `return price * quantity`."],
                    "solution": "def calculate_total(price, quantity):\n    return price * quantity\nprint(calculate_total(49.5, 3))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Write `is_even(n)` returning a `bool` (`True`/`False`) rather than printing it.",
                    "starter_code": "def is_even(n):\n    pass\n",
                    "test_hint": "`return n % 2 == 0`.",
                    "solution": "def is_even(n):\n    return n % 2 == 0\nprint(is_even(4), is_even(7))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t01-q1",
                    "type": "output",
                    "prompt": "What does `def f(): print(5); x = f(); print(x)` output?",
                    "options": ["5 then 5", "5 then None", "None then 5", "Error"],
                    "answer_index": 1,
                    "explanation": "`f()` prints `5` and implicitly returns `None`.",
                }
            ],
        ),
        _unit(
            title="7.2 Positional, keyword and default arguments",
            summary="Pass arguments cleanly and avoid Python's infamous mutable default argument bug (`def f(x=[]):`).",
            why_it_exists="Default values are evaluated **once when `def` runs**, not on every call — mutating a default list leaks state across calls!",
            concept_paragraphs=[
                "Positional arguments match by order; keyword arguments match by parameter name.",
                "Never use a mutable object (`[]`, `{}`) as a default parameter value. Default to `None`, then create a fresh container inside the function body.",
            ],
            analogy="A mutable default list is a single shared whiteboard reused by every student who walks into the room unless you hand each student a fresh blank sheet (`if items is None: items = []`).",
            syntax_variations=[
                {"label": "Safe Default Pattern", "code": "def add_item(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)\n    return items"},
            ],
            demos=[
                {
                    "title": "Mutable default bug vs safe fix",
                    "code": "def add_item_bad(item, items=[]):\n    items.append(item)\n    return items\n\ndef add_item(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)\n    return items\n\nprint(\"bad:\", add_item_bad(1), add_item_bad(2))\nprint(\"good:\", add_item(1), add_item(2))",
                    "expected_output": "bad: [1, 2] [1, 2]\ngood: [1] [2]",
                    "line_by_line": [{"line": "def add_item_bad(item, items=[]):", "explanation": "The same list object is created once at definition time and reused forever."}],
                }
            ],
            common_mistakes=[
                {
                    "title": "Mutable default list",
                    "wrong": "def collect(x, out=[]):\n    out.append(x)\n    return out",
                    "right": "def collect(x, out=None):\n    if out is None:\n        out = []\n    out.append(x)\n    return out",
                    "explanation": "Always default mutable parameters to `None`.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t02-g1",
                    "difficulty": "medium",
                    "prompt": "Fix `def tag(name, tags=[]):` so repeated calls return independent lists.",
                    "starter_code": "def tag(name, tags=[]):\n    tags.append(name)\n    return tags\n",
                    "hints": ["Default `tags=None` and initialize `if tags is None: tags = []`."],
                    "solution": "def tag(name, tags=None):\n    if tags is None:\n        tags = []\n    tags.append(name)\n    return tags\nprint(tag('a'), tag('b'))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Write `introduce(name, course='Computer Science')` and call it once with default and once with keyword arguments.",
                    "starter_code": "def introduce(name, course='Computer Science'):\n    pass\n",
                    "test_hint": "Call `introduce('Asha')` and `introduce(name='Bala', course='Math')`.",
                    "solution": "def introduce(name, course='Computer Science'):\n    print(f'{name} studies {course}.')\nintroduce('Asha')\nintroduce(name='Bala', course='Math')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t02-q1",
                    "type": "output",
                    "prompt": "When is a default parameter expression evaluated in Python?",
                    "options": [
                        "Every time the function is called.",
                        "Once, when the `def` statement is executed.",
                        "Only when the caller mutates it.",
                        "At program exit.",
                    ],
                    "answer_index": 1,
                    "explanation": "Defaults are evaluated once at function definition time.",
                }
            ],
        ),
        _unit(
            title="7.3 *args and **kwargs",
            summary="Accept arbitrary positional arguments into a tuple (`*args`) and keyword arguments into a dict (`**kwargs`).",
            why_it_exists="Essential for flexible APIs, wrapper functions, and decorators that forward arbitrary arguments.",
            concept_paragraphs=[
                "The names `args` and `kwargs` are conventions — the single `*` and double `**` asterisks do the work.",
            ],
            analogy="`*args` scoops extra unnamed parcels into one box (tuple); `**kwargs` places labeled parcels into a labeled rack (dict).",
            syntax_variations=[
                {"label": "Variadic Signature", "code": "def report(title, *scores, **details):\n    print(title, scores, details)"},
            ],
            demos=[
                {
                    "title": "Report with *scores and **details",
                    "code": "def report(title, *scores, **details):\n    print(title)\n    print(\"Scores:\", scores)\n    print(\"Details:\", details)\n\nreport(\"Semester\", 88, 91, 95, student=\"Asha\", year=2)",
                    "expected_output": "Semester\nScores: (88, 91, 95)\nDetails: {'student': 'Asha', 'year': 2}",
                    "line_by_line": [{"line": "*scores, **details", "explanation": "Extra positionals become a tuple; extra keywords become a dict."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Write `total(*nums)` that sums any number of positional numeric arguments.",
                    "starter_code": "def total(*nums):\n    pass\n",
                    "hints": ["`return sum(nums)`."],
                    "solution": "def total(*nums):\n    return sum(nums)\nprint(total(1, 2, 3, 4))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t03-i1",
                    "difficulty": "medium",
                    "prompt": "Write `format_profile(name, **meta)` returning `'name (k=v, ...)'`.",
                    "starter_code": "def format_profile(name, **meta):\n    pass\n",
                    "test_hint": "Join `f'{k}={v}' for k, v in meta.items()`.",
                    "solution": "def format_profile(name, **meta):\n    pairs = ', '.join(f'{k}={v}' for k, v in meta.items())\n    return f'{name} ({pairs})'\nprint(format_profile('Asha', year=2, branch='CSE'))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t03-q1",
                    "type": "concept",
                    "prompt": "Inside `def f(*args, **kwargs):`, what are the types of `args` and `kwargs`?",
                    "options": ["list and set", "tuple and dict", "dict and tuple", "list and dict"],
                    "answer_index": 1,
                    "explanation": "`args` is a `tuple`; `kwargs` is a `dict`.",
                }
            ],
        ),
        _unit(
            title="7.4 Unpacking arguments",
            summary="Spread lists/tuples with `*` and dicts with `**` directly into function calls.",
            why_it_exists="Connects structured data collections directly to regular function signatures cleanly.",
            concept_paragraphs=[
                "At a call site, `*seq` unpacks positional elements and `**mapping` unpacks keyword arguments matching parameter names.",
            ],
            analogy="Unpacking pours ingredients out of a bowl directly into numbered measuring cups.",
            syntax_variations=[
                {"label": "Call-site Unpacking", "code": "multiply(*[2, 3, 4])\nmultiply(**{'a': 5, 'b': 6, 'c': 7})"},
            ],
            demos=[
                {
                    "title": "Unpacking list and dict into multiply",
                    "code": "def multiply(a, b, c):\n    return a * b * c\nvalues = [2, 3, 4]\noptions = {\"a\": 5, \"b\": 6, \"c\": 7}\nprint(multiply(*values))\nprint(multiply(**options))",
                    "expected_output": "24\n210",
                    "line_by_line": [{"line": "multiply(**options)", "explanation": "Matches keys `'a'`, `'b'`, `'c'` to parameters `a`, `b`, `c`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Call `range(*bounds)` where `bounds = (2, 10, 2)` and print the resulting list.",
                    "starter_code": "bounds = (2, 10, 2)\n",
                    "hints": ["`list(range(*bounds))`."],
                    "solution": "bounds = (2, 10, 2)\nprint(list(range(*bounds)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Combine `d1 = {'a': 1}` and `d2 = {'b': 2}` into a new dict using `**` unpacking.",
                    "starter_code": "d1 = {'a': 1}\nd2 = {'b': 2}\n",
                    "test_hint": "`{**d1, **d2}`.",
                    "solution": "d1 = {'a': 1}\nd2 = {'b': 2}\nprint({**d1, **d2})",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t04-q1",
                    "type": "output",
                    "prompt": "What does `max(*[3, 9, 2])` return?",
                    "options": ["[3, 9, 2]", "9", "TypeError", "3"],
                    "answer_index": 1,
                    "explanation": "Unpacks into `max(3, 9, 2)` -> `9`.",
                }
            ],
        ),
        _unit(
            title="7.5 Scope: LEGB (global, nonlocal)",
            summary="Trace Python's exact name lookup order: Local → Enclosing → Global → Built-in, and know when `nonlocal` / `global` apply.",
            why_it_exists="Explains `UnboundLocalError`, closures, and why functions should prefer parameters and return values over global mutation.",
            concept_paragraphs=[
                "When Python reads a name, it searches **L**ocal, **E**nclosing, **G**lobal, then **B**uilt-in scopes.",
                "Assigning inside a function creates a local name by default. Use `nonlocal` to rebind a name in the nearest enclosing function scope; `global` rebinds a module-level name (use sparingly).",
            ],
            analogy="Looking for a screwdriver: check your hands (Local), your room (Enclosing), the garage (Global), then the hardware store (Built-in).",
            syntax_variations=[
                {"label": "nonlocal counter", "code": "def make_counter():\n    count = 0\n    def inc():\n        nonlocal count\n        count += 1\n        return count\n    return inc"},
            ],
            demos=[
                {
                    "title": "Global read vs nonlocal rebind",
                    "code": "def make_counter():\n    count = 0\n    def increment():\n        nonlocal count\n        count += 1\n        return count\n    return increment\n\ncounter = make_counter()\nprint(counter(), counter())",
                    "expected_output": "1 2",
                    "line_by_line": [{"line": "nonlocal count", "explanation": "Without `nonlocal`, `count += 1` would raise `UnboundLocalError`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t05-g1",
                    "difficulty": "medium",
                    "prompt": "Write `make_accumulator(start=0)` returning a function `add(delta)` that updates and returns the running sum using `nonlocal`.",
                    "starter_code": "def make_accumulator(start=0):\n    pass\n",
                    "hints": ["Store `total = start` in outer scope and use `nonlocal total` inside `add`."],
                    "solution": "def make_accumulator(start=0):\n    total = start\n    def add(delta):\n        nonlocal total\n        total += delta\n        return total\n    return add\nacc = make_accumulator(10)\nprint(acc(5), acc(3))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t05-i1",
                    "difficulty": "medium",
                    "prompt": "Identify the 4 scopes of LEGB in order and explain why shadowing `list = [1, 2]` breaks `list('abc')`.",
                    "starter_code": "# avoid shadowing built-ins like list, sum, len!\n",
                    "test_hint": "Local overrides Built-in in LEGB order.",
                    "solution": "# Local -> Enclosing -> Global -> Built-in\nitems = [1, 2]\nprint(list('abc'))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t05-q1",
                    "type": "concept",
                    "prompt": "What is the exact order Python searches scopes?",
                    "options": [
                        "Global, Local, Enclosing, Built-in",
                        "Local, Enclosing, Global, Built-in",
                        "Built-in, Global, Enclosing, Local",
                        "Local, Global, Built-in, Enclosing",
                    ],
                    "answer_index": 1,
                    "explanation": "LEGB = Local, Enclosing, Global, Built-in.",
                }
            ],
        ),
        _unit(
            title="7.6 Lambda and higher-order functions",
            summary="Pass functions as values and use small anonymous `lambda` expressions cleanly (especially as `key=` functions).",
            why_it_exists="Higher-order functions let you customize behavior like sorting order without duplicating entire algorithms.",
            concept_paragraphs=[
                "A `lambda` is a single-expression anonymous function. Use `def` whenever logic needs multiple lines or a clear name.",
            ],
            analogy="A `lambda` is a quick sticky note instruction handed directly to `sorted()` — no need to publish a full manual for `item[1]`.",
            syntax_variations=[
                {"label": "Sort with lambda key", "code": "ranked = sorted(students, key=lambda item: item[1], reverse=True)"},
            ],
            demos=[
                {
                    "title": "Ranking tuples by score",
                    "code": "students = [(\"Asha\", 88), (\"Bala\", 94), (\"Chen\", 81)]\nranked = sorted(students, key=lambda item: item[1], reverse=True)\nprint(ranked)",
                    "expected_output": "[('Bala', 94), ('Asha', 88), ('Chen', 81)]",
                    "line_by_line": [{"line": "key=lambda item: item[1]", "explanation": "Extracts each tuple's score for sorting comparisons."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Sort `['pear', 'fig', 'apple', 'banana']` by word length using `sorted()` and a `lambda`.",
                    "starter_code": "words = ['pear', 'fig', 'apple', 'banana']\n",
                    "hints": ["`key=lambda w: len(w)` (or just `key=len`)."],
                    "solution": "words = ['pear', 'fig', 'apple', 'banana']\nprint(sorted(words, key=lambda w: len(w)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t06-i1",
                    "difficulty": "medium",
                    "prompt": "Write a higher-order function `apply_twice(fn, x)` returning `fn(fn(x))` and test it with `lambda n: n + 3` on `4`.",
                    "starter_code": "def apply_twice(fn, x):\n    pass\n",
                    "test_hint": "Should print `10`.",
                    "solution": "def apply_twice(fn, x):\n    return fn(fn(x))\nprint(apply_twice(lambda n: n + 3, 4))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t06-q1",
                    "type": "concept",
                    "prompt": "What is a restriction of Python `lambda` functions?",
                    "options": [
                        "They cannot take multiple parameters.",
                        "They can only contain a single expression (no multi-line statements).",
                        "They cannot be passed to `sorted()`.",
                        "They cannot access enclosing scope variables.",
                    ],
                    "answer_index": 1,
                    "explanation": "A `lambda` body is limited to a single expression.",
                }
            ],
        ),
        _unit(
            title="7.7 Recursion",
            summary="Design base cases and shrinking recursive steps while understanding Python's call stack and recursion-depth limit.",
            why_it_exists="Trees, graphs, backtracking, divide-and-conquer, and DP are naturally expressed recursively.",
            concept_paragraphs=[
                "Every valid recursive function requires: (1) a **base case** that stops recursion, and (2) a **recursive step** that moves strictly closer to the base case.",
                "Each call pushes a frame with its own locals onto the call stack. Python caps recursion depth to protect memory; for very deep inputs, prefer iteration instead of blindly raising `sys.setrecursionlimit`.",
            ],
            analogy="Russian nesting dolls: open one smaller doll at a time until you reach the solid tiny doll (base case), then close them back up in reverse order.",
            syntax_variations=[
                {"label": "Factorial", "code": "def factorial(n):\n    if n < 0: raise ValueError('n must be non-negative')\n    if n <= 1: return 1\n    return n * factorial(n - 1)"},
            ],
            demos=[
                {
                    "title": "Tracing factorial(5)",
                    "code": "def factorial(n):\n    if n < 0:\n        raise ValueError(\"n must be non-negative\")\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(5))",
                    "expected_output": "120",
                    "line_by_line": [{"line": "return n * factorial(n - 1)", "explanation": "Unwinds after hitting `n == 1`: 1 -> 2 -> 6 -> 24 -> 120."}],
                    "trace": ["f(5) -> 5 * f(4)", "f(4) -> 4 * f(3)", "f(3) -> 3 * f(2)", "f(2) -> 2 * f(1)", "f(1) -> 1 (base case)", "Unwind -> 120"],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t07-g1",
                    "difficulty": "medium",
                    "prompt": "Write a recursive `sum_to(n)` returning `1 + 2 + ... + n` with base case `n <= 0`.",
                    "starter_code": "def sum_to(n):\n    pass\n",
                    "hints": ["If `n <= 0: return 0`, else `return n + sum_to(n - 1)`."],
                    "solution": "def sum_to(n):\n    if n <= 0:\n        return 0\n    return n + sum_to(n - 1)\nprint(sum_to(5))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t07-i1",
                    "difficulty": "medium",
                    "prompt": "Write recursive `reverse_str(s)` reversing a string with base case `len(s) <= 1`.",
                    "starter_code": "def reverse_str(s):\n    pass\n",
                    "test_hint": "`reverse_str(s[1:]) + s[0]`.",
                    "solution": "def reverse_str(s):\n    if len(s) <= 1:\n        return s\n    return reverse_str(s[1:]) + s[0]\nprint(reverse_str('python'))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t07-q1",
                    "type": "concept",
                    "prompt": "What happens if a recursive function lacks a reachable base case?",
                    "options": [
                        "It returns `0`.",
                        "It raises `RecursionError` after exceeding Python's call-stack depth limit.",
                        "Python converts it into a `while` loop.",
                        "It returns `None`.",
                    ],
                    "answer_index": 1,
                    "explanation": "Unbounded recursion exhausts the recursion limit and raises `RecursionError`.",
                }
            ],
        ),
        _unit(
            title="7.8 Docstrings and type hints",
            summary="Document intent with docstrings and expected types with annotations — knowing Python does NOT enforce hints at runtime.",
            why_it_exists="Clean docstrings and annotations help editors, linters, interviewers, and future you understand code instantly.",
            concept_paragraphs=[
                "Type hints (`values: list[float] -> float`) are metadata for humans and static checkers (like mypy/pyright); Python does **not** raise runtime errors if a wrong type is passed.",
            ],
            analogy="Type hints are sticky-note labels on pipes — they help plumbers inspect the system, though water itself isn't blocked at runtime.",
            syntax_variations=[
                {"label": "Annotated Function", "code": "def average(values: list[float]) -> float:\n    \"\"\"Return the arithmetic mean of a non-empty list.\"\"\"\n    if not values:\n        raise ValueError('values cannot be empty')\n    return sum(values) / len(values)"},
            ],
            demos=[
                {
                    "title": "Docstring & type hints",
                    "code": "def average(values: list[float]) -> float:\n    \"\"\"Return the arithmetic mean of a non-empty list.\"\"\"\n    if not values:\n        raise ValueError(\"values cannot be empty\")\n    return sum(values) / len(values)\n\nprint(average([10.0, 20.0, 30.0]))\nprint(average.__doc__)",
                    "expected_output": "20.0\nReturn the arithmetic mean of a non-empty list.",
                    "line_by_line": [{"line": "average.__doc__", "explanation": "Python stores the first string literal inside a function as its `__doc__`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch07-t08-g1",
                    "difficulty": "easy",
                    "prompt": "Add type hints and a concise docstring to `def greet(name): return f'Hi, {name}'`.",
                    "starter_code": "def greet(name):\n    return f'Hi, {name}'\n",
                    "hints": ["`name: str` and `-> str`."],
                    "solution": "def greet(name: str) -> str:\n    \"\"\"Return a greeting message for name.\"\"\"\n    return f'Hi, {name}'\nprint(greet('Asha'))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch07-t08-i1",
                    "difficulty": "easy",
                    "prompt": "Write an annotated `clamp(val: int, lo: int, hi: int) -> int` with a docstring.",
                    "starter_code": "# clamp val into [lo, hi]\n",
                    "test_hint": "`max(lo, min(hi, val))`.",
                    "solution": "def clamp(val: int, lo: int, hi: int) -> int:\n    \"\"\"Restrict val to the closed interval [lo, hi].\"\"\"\n    return max(lo, min(hi, val))\nprint(clamp(15, 0, 10))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch07-t08-q1",
                    "type": "concept",
                    "prompt": "Does Python automatically reject wrong argument types at runtime when type hints are present?",
                    "options": [
                        "Yes, it raises `TypeError` immediately.",
                        "No — type hints are not enforced automatically at runtime.",
                        "Only inside classes.",
                        "Only for `int` and `str`.",
                    ],
                    "answer_index": 1,
                    "explanation": "Type hints document intent for static tools and readers; runtime validation still requires explicit code.",
                }
            ],
        ),
    ],
    "py-ch08-comprehensions-functional": [
        _unit(
            title="8.1 List comprehensions",
            summary="Transform and filter iterables cleanly in one readable expression.",
            why_it_exists="Replaces noisy `res = [] / for / if / res.append` boilerplate with concise, declarative intent.",
            concept_paragraphs=[
                "Syntax: `[expression for item in iterable if condition]`. Prefer clarity — if a comprehension nests more than 2 loops or is hard to read, use a normal `for` loop.",
            ],
            analogy="A factory conveyor belt with an optional filter gate and a transformer stamp.",
            syntax_variations=[
                {"label": "Transform & Filter", "code": "squares = [n * n for n in numbers]\nevens = [n for n in numbers if n % 2 == 0]"},
            ],
            demos=[
                {
                    "title": "Squares and evens",
                    "code": "numbers = [1, 2, 3, 4, 5]\nsquares = [n * n for n in numbers]\nevens = [n for n in numbers if n % 2 == 0]\nprint(squares)\nprint(evens)",
                    "expected_output": "[1, 4, 9, 16, 25]\n[2, 4]",
                    "line_by_line": [{"line": "if n % 2 == 0", "explanation": "Filters items before including them in the resulting list."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch08-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Produce the uppercase versions of words longer than 3 letters from `['hi', 'code', 'py', 'array']`.",
                    "starter_code": "words = ['hi', 'code', 'py', 'array']\n",
                    "hints": ["`[w.upper() for w in words if len(w) > 3]`."],
                    "solution": "words = ['hi', 'code', 'py', 'array']\nprint([w.upper() for w in words if len(w) > 3])",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch08-t01-i1",
                    "difficulty": "medium",
                    "prompt": "Flatten `matrix = [[1, 2], [3, 4], [5]]` into `[1, 2, 3, 4, 5]` using a list comprehension.",
                    "starter_code": "matrix = [[1, 2], [3, 4], [5]]\n",
                    "test_hint": "`[x for row in matrix for x in row]`.",
                    "solution": "matrix = [[1, 2], [3, 4], [5]]\nprint([x for row in matrix for x in row])",
                }
            ],
            assessment_items=[
                {
                    "id": "ch08-t01-q1",
                    "type": "output",
                    "prompt": "What does `[x * 2 for x in range(4) if x % 2 == 1]` produce?",
                    "options": ["[0, 2, 4, 6]", "[2, 6]", "[1, 3]", "[4, 6]"],
                    "answer_index": 1,
                    "explanation": "Odd numbers in `range(4)` are 1 and 3; doubled -> `[2, 6]`.",
                }
            ],
        ),
        _unit(
            title="8.2 Dictionary and set comprehensions",
            summary="Build dictionaries (`{k: v for ...}`) and unique sets (`{x for ...}`) cleanly in one pass.",
            why_it_exists="Great for indexing lookup maps, inverting dictionaries, and extracting unique normalized tokens.",
            concept_paragraphs=[
                "Dict comprehension uses `key: value` inside `{}`; set comprehension omits the colon.",
            ],
            analogy="Same assembly line as list comprehensions, dropping finished items into either a labeled cabinet (`dict`) or a unique stamp album (`set`).",
            syntax_variations=[
                {"label": "Dict & Set", "code": "lengths = {w: len(w) for w in words}\nfirst_letters = {w[0] for w in words}"},
            ],
            demos=[
                {
                    "title": "Mapping word lengths and first letters",
                    "code": "words = [\"cat\", \"elephant\", \"dog\"]\nlengths = {w: len(w) for w in words}\nfirst_letters = {w[0] for w in words}\nprint(lengths)\nprint(sorted(first_letters))",
                    "expected_output": "{'cat': 3, 'elephant': 8, 'dog': 3}\n['c', 'd', 'e']",
                    "line_by_line": [{"line": "{w[0] for w in words}", "explanation": "Creates a `set` of unique initial characters."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch08-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Invert `d = {'a': 1, 'b': 2}` into `{1: 'a', 2: 'b'}` using a dict comprehension.",
                    "starter_code": "d = {'a': 1, 'b': 2}\n",
                    "hints": ["`{v: k for k, v in d.items()}`."],
                    "solution": "d = {'a': 1, 'b': 2}\nprint({v: k for k, v in d.items()})",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch08-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Extract the set of unique vowels present in `'algorithm'`.",
                    "starter_code": "word = 'algorithm'\n",
                    "test_hint": "`{ch for ch in word if ch in 'aeiou'}`.",
                    "solution": "word = 'algorithm'\nprint(sorted({ch for ch in word if ch in 'aeiou'}))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch08-t02-q1",
                    "type": "output",
                    "prompt": "What type is `{x * x for x in [1, 2, 2]}`?",
                    "options": ["list", "dict", "set", "tuple"],
                    "answer_index": 2,
                    "explanation": "Braces with no `:` produce a `set` -> `{1, 4}`.",
                }
            ],
        ),
        _unit(
            title="8.3 Generator expressions",
            summary="Use parenthesized generator expressions `(expr for ...)` to stream values lazily with tiny memory.",
            why_it_exists="Passing a generator expression directly to `sum()`, `any()`, or `all()` avoids allocating huge temporary lists.",
            concept_paragraphs=[
                "A generator expression looks like a list comprehension with `()` instead of `[]`. It produces items **one at a time on demand** (lazily) and can be consumed only once.",
            ],
            analogy="Instead of printing all 1 million pages upfront (`[...]`), a generator prints one page only when the reader turns to it (`(...)`).",
            syntax_variations=[
                {"label": "Lazy Pipeline", "code": "squares = (n * n for n in range(1000))\ntotal = sum(n * n for n in range(1000))"},
            ],
            demos=[
                {
                    "title": "Consuming a generator expression",
                    "code": "squares = (n * n for n in [1, 2, 3, 4])\nfor sq in squares:\n    print(sq, end=\" \")\nprint()\nprint(\"second pass:\", list(squares))",
                    "expected_output": "1 4 9 16 \nsecond pass: []",
                    "line_by_line": [{"line": "list(squares)", "explanation": "Empty on the second pass because generators are one-pass iterators."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch08-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Sum the squares of `1..10` using a generator expression inside `sum()`.",
                    "starter_code": "# no square brackets needed\n",
                    "hints": ["`sum(n * n for n in range(1, 11))`."],
                    "solution": "print(sum(n * n for n in range(1, 11)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch08-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Use `any()` with a generator expression to check if any word in `['cat', 'tiger', 'ox']` has length > 4.",
                    "starter_code": "words = ['cat', 'tiger', 'ox']\n",
                    "test_hint": "`any(len(w) > 4 for w in words)` stops as soon as `'tiger'` matches!",
                    "solution": "words = ['cat', 'tiger', 'ox']\nprint(any(len(w) > 4 for w in words))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch08-t03-q1",
                    "type": "output",
                    "prompt": "What does `g = (x for x in [1, 2]); print(list(g), list(g))` print?",
                    "options": ["[1, 2] [1, 2]", "[1, 2] []", "[] []", "TypeError"],
                    "answer_index": 1,
                    "explanation": "Generator expressions are exhausted after one full pass.",
                }
            ],
        ),
        _unit(
            title="8.4 map(), filter(), any() and all()",
            summary="Apply functional transforms, filters, and short-circuit boolean checks cleanly.",
            why_it_exists="`any()` and `all()` are crystal-clear and short-circuit immediately; `map()` and `filter()` return lazy iterators useful with existing callables like `int` or `str`.",
            concept_paragraphs=[
                "`map(func, iterable)` and `filter(func, iterable)` return iterators (not lists). `all([])` returns `True` (vacuous truth), while `any([])` returns `False`.",
            ],
            analogy="`any()` is an OR chain across every item; `all()` is an AND chain across every item.",
            syntax_variations=[
                {"label": "Functional Tools", "code": "list(map(str, [1, 2]))\nlist(filter(None, [0, 1, 2]))\nany(x < 0 for x in values)\nall(x > 0 for x in values)"},
            ],
            tables=[
                {
                    "title": "Functional Built-ins (Handbook Table)",
                    "headers": ["Function", "Purpose", "Example"],
                    "rows": [
                        ["map(function, iterable)", "Apply a function to each item; returns an iterator.", "list(map(str, [1, 2]))"],
                        ["filter(function, iterable)", "Keep items for which the function is truthy.", "list(filter(None, [0, 1, 2]))"],
                        ["any(iterable)", "True if at least one item is truthy.", 'any([0, "", 5]) -> True'],
                        ["all(iterable)", "True if every item is truthy; True for an empty iterable.", "all([1, 2, 3]) -> True"],
                    ],
                }
            ],
            demos=[
                {
                    "title": "map, filter, any, all",
                    "code": "values = [1, 2, 3, 4, 5]\nprint(list(map(lambda x: x * 2, values)))\nprint(list(filter(lambda x: x % 2 == 0, values)))\nprint(any(x < 0 for x in values))\nprint(all(x > 0 for x in values))",
                    "expected_output": "[2, 4, 6, 8, 10]\n[2, 4]\nFalse\nTrue",
                    "line_by_line": [{"line": "list(map(...))", "explanation": "Materializes the lazy iterator into a list for printing."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch08-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Convert `['10', '20', '30']` into `[10, 20, 30]` using `map()`.",
                    "starter_code": "raw = ['10', '20', '30']\n",
                    "hints": ["`list(map(int, raw))`."],
                    "solution": "raw = ['10', '20', '30']\nprint(list(map(int, raw)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch08-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Use `all()` to verify every number in `[2, 4, 6, 8]` is even.",
                    "starter_code": "nums = [2, 4, 6, 8]\n",
                    "test_hint": "`all(n % 2 == 0 for n in nums)`.",
                    "solution": "nums = [2, 4, 6, 8]\nprint(all(n % 2 == 0 for n in nums))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch08-t04-q1",
                    "type": "output",
                    "prompt": "What does `all([])` return in Python?",
                    "options": ["False", "True", "None", "ValueError"],
                    "answer_index": 1,
                    "explanation": "By vacuous truth, `all([])` returns `True` (no element is falsy).",
                }
            ],
        ),
        _unit(
            title="8.5 Sorting and key functions",
            summary="Sort complex objects cleanly using `key=` functions and rely on Python's **stable** sorting guarantee.",
            why_it_exists="Nearly every interval, ranking, and greedy interview problem requires sorting records by a custom key or tie-breaker.",
            concept_paragraphs=[
                "A key function transforms each item into a comparison key (called once per element — fast!).",
                "Python's sort is **stable**: items with equal keys preserve their exact original relative order.",
            ],
            analogy="Instead of shuffling heavy boxes repeatedly, attach a weight tag (`key=`) to each box, sort the tags, and keep equally heavy boxes in the order they arrived.",
            syntax_variations=[
                {"label": "Key Functions", "code": "by_age = sorted(people, key=lambda p: p['age'])\noldest = max(people, key=lambda p: p['age'])"},
            ],
            demos=[
                {
                    "title": "Stable sort preserving Asha before Chen",
                    "code": "people = [\n    {\"name\": \"Asha\", \"age\": 20},\n    {\"name\": \"Bala\", \"age\": 18},\n    {\"name\": \"Chen\", \"age\": 20},\n]\nby_age = sorted(people, key=lambda p: p[\"age\"])\nprint([p[\"name\"] for p in by_age])\nprint(max(people, key=lambda p: p[\"age\"])[\"name\"])",
                    "expected_output": "['Bala', 'Asha', 'Chen']\nAsha",
                    "line_by_line": [{"line": "by_age", "explanation": "Asha and Chen both have age 20; stability keeps Asha ahead of Chen."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch08-t05-g1",
                    "difficulty": "medium",
                    "prompt": "Sort `[(1, 3), (2, 1), (1, 1)]` by second item ascending, breaking ties by first item ascending.",
                    "starter_code": "pairs = [(1, 3), (2, 1), (1, 1)]\n",
                    "hints": ["Return a tuple key: `key=lambda p: (p[1], p[0])`."],
                    "solution": "pairs = [(1, 3), (2, 1), (1, 1)]\nprint(sorted(pairs, key=lambda p: (p[1], p[0])))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch08-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Find the shortest word in `['python', 'go', 'rust', 'c']` using `min(..., key=len)`.",
                    "starter_code": "langs = ['python', 'go', 'rust', 'c']\n",
                    "test_hint": "`min(langs, key=len)`.",
                    "solution": "langs = ['python', 'go', 'rust', 'c']\nprint(min(langs, key=len))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch08-t05-q1",
                    "type": "concept",
                    "prompt": "What does 'stable sort' guarantee?",
                    "options": [
                        "Sorting always takes O(n) time.",
                        "Items with equal keys keep their original relative order.",
                        "Sorting works only on numbers.",
                        "The input list is never mutated.",
                    ],
                    "answer_index": 1,
                    "explanation": "Stability preserves the original order of tied elements.",
                }
            ],
        ),
        _unit(
            title="8.6 Useful built-ins",
            summary="Keep Python's everyday power built-ins at your fingertips: `enumerate`, `zip`, `sorted`, `min`, `max`, `sum`, `reversed`, `len`, `range`.",
            why_it_exists="Knowing the built-ins prevents reinventing tested C-speed helpers during interviews.",
            concept_paragraphs=[
                "`reversed(seq)` returns a lazy reverse iterator (unlike `seq.reverse()` which mutates in place).",
                "`sum(iterable, start=0)` works nicely on numeric iterables (for strings, always use `''.join()`).",
            ],
            analogy="Your everyday carpenter's belt — reach for these before crafting custom loops.",
            syntax_variations=[
                {"label": "Everyday Built-ins", "code": "sum([1, 2, 3], start=10)  # 16\nlist(reversed([1, 2, 3]))  # [3, 2, 1]"},
            ],
            tables=[
                {
                    "title": "Useful Built-ins (Handbook Table)",
                    "headers": ["Function", "Use"],
                    "rows": [
                        ["enumerate(iterable, start=0)", "Pair each item with an index."],
                        ["zip(*iterables)", "Combine iterables item by item."],
                        ["sorted(iterable, key=None, reverse=False)", "Return a sorted list."],
                        ["min(iterable, key=None), max(...)", "Find the smallest or largest item."],
                        ["sum(iterable, start=0)", "Add numeric values."],
                        ["reversed(sequence)", "Return a reverse iterator for a reversible sequence."],
                        ["len(x), range(...)", "Get a collection length; create a range of integers."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Combining built-ins cleanly",
                    "code": "nums = [4, 7, 1, 9]\nprint(len(nums), sum(nums), min(nums), max(nums))\nprint(list(reversed(nums)))",
                    "expected_output": "4 21 1 9\n[9, 1, 7, 4]",
                    "line_by_line": [{"line": "list(reversed(nums))", "explanation": "Leaves `nums` untouched and iterates backward."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch08-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Print `(min, max, average)` of `scores = [72, 85, 91, 68]` using built-ins.",
                    "starter_code": "scores = [72, 85, 91, 68]\n",
                    "hints": ["`sum(scores) / len(scores)`."],
                    "solution": "scores = [72, 85, 91, 68]\nprint(min(scores), max(scores), sum(scores) / len(scores))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch08-t06-i1",
                    "difficulty": "easy",
                    "prompt": "Use `reversed()` and `enumerate()` to iterate `[10, 20, 30]` backward with step numbers starting at 1.",
                    "starter_code": "nums = [10, 20, 30]\n",
                    "test_hint": "`enumerate(reversed(nums), start=1)`.",
                    "solution": "nums = [10, 20, 30]\nfor i, v in enumerate(reversed(nums), start=1):\n    print(i, v)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch08-t06-q1",
                    "type": "output",
                    "prompt": "What does `sum([1, 2, 3], start=10)` return?",
                    "options": ["6", "10", "16", "TypeError"],
                    "answer_index": 2,
                    "explanation": "Starts accumulating at 10: 10 + 1 + 2 + 3 = 16.",
                }
            ],
        ),
    ],
}
