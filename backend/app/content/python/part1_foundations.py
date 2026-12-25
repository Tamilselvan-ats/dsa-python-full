"""Canonical Python Handbook Lessons — Part 1: Chapters 1 to 5.

Each chapter maps directly to its handbook subsections and populates the 6-stage
Teaching Engine: Concept -> Code Demos -> Guided Practice -> Independent Practice
-> Mastery Assessment -> Completion.
"""

from __future__ import annotations


def _unit(
    title: str,
    summary: str,
    why_it_exists: str,
    concept_paragraphs: list[str],
    analogy: str,
    syntax_variations: list[dict],
    tables: list[dict] | None = None,
    demos: list[dict] | None = None,
    common_mistakes: list[dict] | None = None,
    guided_exercises: list[dict] | None = None,
    independent_exercises: list[dict] | None = None,
    assessment_items: list[dict] | None = None,
    official_links: list[dict] | None = None,
    estimated_minutes: int = 20,
    requires_coding_evidence: bool = True,
) -> dict:
    return {
        "title": title,
        "summary": summary,
        "estimated_minutes": estimated_minutes,
        "requires_coding_evidence": requires_coding_evidence,
        "content": {
            "source": "handbook",
            "learning_loop": [
                "Read the explanation",
                "Run the sample",
                "Modify the sample",
                "Write a small version from memory",
                "Explain what happens",
            ],
            "why_it_exists": why_it_exists,
            "concept_paragraphs": concept_paragraphs,
            "analogy": analogy,
            "syntax_variations": syntax_variations,
            "tables": tables or [],
            "demos": demos or [],
            "common_mistakes": common_mistakes or [],
            "guided_exercises": guided_exercises or [],
            "independent_exercises": independent_exercises or [],
            "assessment_items": assessment_items or [],
            "official_links": official_links or [],
        },
    }


CHAPTERS_1_TO_5: dict[str, list[dict]] = {
    "py-ch01-mental-model": [
        _unit(
            title="1.1 Statements, expressions and indentation",
            summary="Distinguish value-producing expressions from action-performing statements and group blocks with 4-space indentation.",
            why_it_exists="Python replaces curly braces with readable indentation so the visual structure of your code matches the exact blocks Python executes.",
            concept_paragraphs=[
                "Python is a high-level, general-purpose programming language. You write statements in a `.py` file or an interactive interpreter; Python executes those statements and creates objects as the program runs.",
                "An expression produces a value (for example, `10 + 5` evaluates to `15`). A statement performs an action, such as assigning a value (`result = 10 + 5`), starting an `if` branch or loop, or defining a function.",
                "Python uses indentation — 4 spaces per level by convention — to group statements inside a block such as an `if`, `for`, `while`, `def`, or `class`. Mixing tabs and spaces or misaligning a line raises `IndentationError`.",
            ],
            analogy="Think of expressions as ingredients that evaluate to a dish, statements as kitchen instructions ('store this dish on counter result'), and indentation as nested outline levels showing which steps belong inside a rule.",
            syntax_variations=[
                {"label": "Expression vs Statement", "code": "10 + 5              # expression -> produces 15\nresult = 10 + 5     # assignment statement"},
                {"label": "Indented Block (4 spaces)", "code": "if result > 10:\n    print('Greater than ten')\n    print(f'result = {result}')"},
            ],
            demos=[
                {
                    "title": "Expression, assignment, and indented block",
                    "code": "# Expression: 10 + 5 produces the value 15\nresult = 10 + 5  # Assignment statement\nif result > 10:\n    print(\"The result is greater than ten\")\n    print(f\"result = {result}\")",
                    "expected_output": "The result is greater than ten\nresult = 15",
                    "line_by_line": [
                        {"line": "result = 10 + 5", "explanation": "Evaluates expression 10 + 5 to int 15, then binds name `result` to it."},
                        {"line": "if result > 10:", "explanation": "Header statement ending with `:`. `result > 10` evaluates to True."},
                        {"line": "    print(...)", "explanation": "Both 4-space-indented lines belong to the `if` body and execute in order."},
                    ],
                    "trace": ["result -> 15", "result > 10 -> True", "Enter block -> print both lines"],
                }
            ],
            common_mistakes=[
                {
                    "title": "Missing colon or wrong indentation",
                    "wrong": "if result > 10\nprint('big')",
                    "right": "if result > 10:\n    print('big')",
                    "explanation": "Compound statements always end with `:` and every statement inside the block must share identical indentation (4 spaces).",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch01-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Assign `total` to the expression `8 * 4 + 3` and print `'High'` inside an `if` block when `total > 30`.",
                    "starter_code": "total = # your expression\n# add if block\n",
                    "hints": [
                        "First compute `8 * 4 + 3` and bind it to `total`.",
                        "Use `if total > 30:` with a colon at the end.",
                        "Indent `print('High')` by 4 spaces on the next line.",
                    ],
                    "solution": "total = 8 * 4 + 3\nif total > 30:\n    print('High')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch01-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Write a snippet that stores `price = 250`, computes `final_price = price - 30`, and prints both the value and `'Discount applied'` only if `final_price < price`.",
                    "starter_code": "price = 250\n# complete here\n",
                    "test_hint": "Expected output includes 220 and 'Discount applied'.",
                    "solution": "price = 250\nfinal_price = price - 30\nif final_price < price:\n    print('Discount applied')\n    print(final_price)",
                },
                {
                    "id": "ch01-t01-i2",
                    "difficulty": "medium",
                    "prompt": "Write two lines using nested `if` blocks: check `score = 88` is `>= 50`, and inside that block check `>= 85` to print `'Distinction'`.",
                    "starter_code": "score = 88\n# nested blocks\n",
                    "test_hint": "Inner block should be indented 8 spaces (2 levels).",
                    "solution": "score = 88\nif score >= 50:\n    print('Passed')\n    if score >= 85:\n        print('Distinction')",
                },
            ],
            assessment_items=[
                {
                    "id": "ch01-t01-q1",
                    "type": "concept",
                    "prompt": "What is the key difference between an expression and a statement in Python?",
                    "options": [
                        "An expression produces a value; a statement performs an action.",
                        "Expressions only work with numbers; statements only work with strings.",
                        "Statements always return a value; expressions cannot be printed.",
                        "There is no difference in Python.",
                    ],
                    "answer_index": 0,
                    "explanation": "An expression like `10 + 5` evaluates to a value, whereas a statement like `result = 10 + 5` or `if ...:` performs an action.",
                },
                {
                    "id": "ch01-t01-q2",
                    "type": "debug",
                    "prompt": "Which indentation rule follows standard Python convention?",
                    "options": [
                        "Use curly braces `{}` around blocks.",
                        "Use 4 spaces per indentation level.",
                        "Indent with 2 spaces inside functions and tabs inside loops.",
                        "Indentation is optional if you add semicolons.",
                    ],
                    "answer_index": 1,
                    "explanation": "PEP 8 and the handbook specify 4 spaces per indentation level for block grouping.",
                },
                {
                    "id": "ch01-t01-q3",
                    "type": "output",
                    "prompt": "What does this print?\n```python\nx = 5\nif x > 10:\n    print('A')\nprint('B')\n```",
                    "options": ["A", "B", "A then B", "Nothing"],
                    "answer_index": 1,
                    "explanation": "`print('B')` is NOT indented inside the `if` block, so it runs unconditionally.",
                },
            ],
            official_links=[
                {"label": "Python Tutorial — An Informal Introduction", "url": "https://docs.python.org/3/tutorial/introduction.html"}
            ],
        ),
        _unit(
            title="1.2 Comments and names (snake_case, CapWords, object binding)",
            summary="Master Python's naming conventions and the critical mental model that variables are names bound to objects, not boxes.",
            why_it_exists="Thinking of variables as 'boxes holding values' breaks immediately with lists and aliasing. Thinking of names as sticky-note labels attached to objects makes mutability, identity, and copying crystal clear.",
            concept_paragraphs=[
                "Use `#` for single-line comments. A good comment explains intent or a non-obvious decision — never what the code already says obviously.",
                "Naming conventions: `snake_case` for variables and functions (`total_price`, `calculate_average()`), `CapWords` for classes (`StudentRecord`, `BankAccount`). Names are case-sensitive: `score`, `Score`, and `SCORE` are three distinct names.",
                "Most important rule: **A name refers to an object.** Assignment (`alias = scores`) binds another name to the *exact same object* — it does NOT copy the object.",
            ],
            analogy="Imagine objects sitting on a table (a list `[10, 20, 30]`). A variable name is a luggage tag tied to that object. Doing `alias = scores` ties a second tag to the same bag; appending via `alias` puts `40` inside the bag both tags point to.",
            syntax_variations=[
                {"label": "Conventions", "code": "total_price = 199.5     # snake_case variable\ndef calculate_average(xs): ...  # snake_case function\nclass StudentRecord: ...        # CapWords class"},
                {"label": "Name Binding / Aliasing", "code": "scores = [10, 20, 30]\nalias = scores\nalias.append(40)\nprint(scores)  # [10, 20, 30, 40]"},
            ],
            demos=[
                {
                    "title": "Two names bound to one list object",
                    "code": "score = 90\nanother_name = score  # Both names refer to the same integer object\n\nscores = [10, 20, 30]\nalias = scores        # alias refers to the same list\nalias.append(40)\nprint(scores)         # [10, 20, 30, 40]\nprint(scores is alias)",
                    "expected_output": "[10, 20, 30, 40]\nTrue",
                    "line_by_line": [
                        {"line": "scores = [10, 20, 30]", "explanation": "Creates a list object and binds name `scores` to it."},
                        {"line": "alias = scores", "explanation": "Binds `alias` to the SAME list object — zero copy occurs."},
                        {"line": "alias.append(40)", "explanation": "Mutates that shared list object in place."},
                        {"line": "print(scores)", "explanation": "Reads the same list object, so 40 is visible via `scores` too."},
                    ],
                    "trace": ["scores -> List#1 [10,20,30]", "alias -> List#1", "append(40) mutates List#1 -> [10,20,30,40]"],
                }
            ],
            common_mistakes=[
                {
                    "title": "Assuming `b = a` copies a list",
                    "wrong": "original = [1, 2]\ncopy_list = original\ncopy_list.append(3)  # Oops! original is now [1, 2, 3]",
                    "right": "original = [1, 2]\ncopy_list = original.copy()\ncopy_list.append(3)  # original stays [1, 2]",
                    "explanation": "Assignment only rebinds a name. Call `.copy()` (or `list(original)`) when you want a separate list.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch01-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Create `a = [5, 6]`, bind `b = a`, append `7` via `b`, then print `a` and `a is b`.",
                    "starter_code": "a = [5, 6]\n# bind b, mutate via b, print results\n",
                    "hints": ["`b = a` creates an alias.", "Use `b.append(7)`.", "Print `a` and `a is b`."],
                    "solution": "a = [5, 6]\nb = a\nb.append(7)\nprint(a)\nprint(a is b)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch01-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Create a list `nums = [1, 2]`, make an independent copy `other`, append `3` to `other`, and verify `nums` is unchanged and `nums is other` is `False`.",
                    "starter_code": "nums = [1, 2]\n# create independent copy\n",
                    "test_hint": "Use `.copy()` or slicing `nums[:]`.",
                    "solution": "nums = [1, 2]\nother = nums.copy()\nother.append(3)\nprint(nums, other, nums is other)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch01-t02-q1",
                    "type": "output",
                    "prompt": "What does this print?\n```python\na = [1, 2]\nb = a\nb.append(3)\nprint(len(a))\n```",
                    "options": ["2", "3", "Error", "None"],
                    "answer_index": 1,
                    "explanation": "`b` and `a` refer to the exact same list object, so appending via `b` changes `len(a)` to 3.",
                },
                {
                    "id": "ch01-t02-q2",
                    "type": "concept",
                    "prompt": "Which statement about Python names is accurate?",
                    "options": [
                        "Names are case-insensitive (`score == Score`).",
                        "Class names normally use `CapWords`; variables/functions use `snake_case`.",
                        "Assignment always deep-copies the right-hand object.",
                        "Comments should repeat every line of code verbatim.",
                    ],
                    "answer_index": 1,
                    "explanation": "Python names are case-sensitive, assignment binds references without copying, and standard conventions use `snake_case` and `CapWords`.",
                },
            ],
        ),
        _unit(
            title="1.3 Dynamic typing",
            summary="Understand that objects carry types in Python — names can be rebound to objects of any type, yet operations still require compatible types.",
            why_it_exists="Dynamic typing lets you write concise, flexible code without boilerplate type declarations while still enforcing type safety at runtime when incompatible operations run.",
            concept_paragraphs=[
                "In Python, a variable name is not permanently locked to `int` or `str`. **The object has a type**, and a name can later be rebound to an object of a completely different type.",
                "Dynamic typing does NOT mean 'types don't matter'! Adding an `int` and a `str` (`42 + '1'`) still raises a `TypeError` because Python is also *strongly typed* about incompatible operations.",
                "Use `type(obj)` when inspecting what kind of object a name currently refers to.",
            ],
            analogy="A name tag isn't printed on plastic as 'INTEGER ONLY' — you can move the tag from a number object onto a text object. The objects themselves still strictly know what they are.",
            syntax_variations=[
                {"label": "Rebinding a name", "code": "value = 42\nprint(type(value))  # <class 'int'>\nvalue = 'forty-two'\nprint(type(value))  # <class 'str'>"},
            ],
            demos=[
                {
                    "title": "Inspecting dynamic rebinding",
                    "code": "value = 42\nprint(type(value))\nvalue = \"forty-two\"\nprint(type(value))",
                    "expected_output": "<class 'int'>\n<class 'str'>",
                    "line_by_line": [
                        {"line": "value = 42", "explanation": "Creates int 42 and binds `value` to it."},
                        {"line": "print(type(value))", "explanation": "Inspects the object currently bound to `value` -> `int`."},
                        {"line": "value = \"forty-two\"", "explanation": "Rebinds `value` to a new `str` object; int 42 is untouched."},
                        {"line": "print(type(value))", "explanation": "Now `value` points to a `str` object."},
                    ],
                }
            ],
            common_mistakes=[
                {
                    "title": "Mixing incompatible types",
                    "wrong": "print('Age: ' + 20)  # TypeError",
                    "right": "print(f'Age: {20}')  # or 'Age: ' + str(20)",
                    "explanation": "Dynamic typing does not auto-convert integers to strings during `+` concatenation.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch01-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Bind `item` to `100`, print its type, rebind `item` to `3.14`, print its type, then rebind to `False` and print its type.",
                    "starter_code": "item = 100\n# print types across rebindings\n",
                    "hints": ["Use `type(item)`.", "Reassign `item = 3.14` and `item = False`."],
                    "solution": "item = 100\nprint(type(item))\nitem = 3.14\nprint(type(item))\nitem = False\nprint(type(item))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch01-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Safely print `'Score: '` followed by integer `95` using an f-string without raising `TypeError`.",
                    "starter_code": "score = 95\n# print message\n",
                    "test_hint": "Use `f'Score: {score}'`.",
                    "solution": "score = 95\nprint(f'Score: {score}')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch01-t03-q1",
                    "type": "concept",
                    "prompt": "In Python, what owns the type information?",
                    "options": [
                        "The variable name permanently",
                        "The object in memory",
                        "The file extension",
                        "Only function parameters",
                    ],
                    "answer_index": 1,
                    "explanation": "In Python, objects carry types; names are simply references that can be rebound to objects of other types.",
                },
                {
                    "id": "ch01-t03-q2",
                    "type": "output",
                    "prompt": "What happens when you run `'10' + 5`?",
                    "options": ["'105'", "15", "TypeError", "ValueError"],
                    "answer_index": 2,
                    "explanation": "Python does not implicitly coerce `int` to `str` for `+`, raising `TypeError`.",
                },
            ],
        ),
    ],
    "py-ch02-types-io": [
        _unit(
            title="2.1 Core built-in types (int, float, complex, bool, str, NoneType)",
            summary="Know every fundamental Python value type and why bool subclasses int and Python ints never overflow fixed 64-bit bounds.",
            why_it_exists="A type defines what a value represents and which operations are valid — preventing silent numeric corruption or invalid string math.",
            concept_paragraphs=[
                "Python's six core scalar built-in types are `int`, `float`, `complex`, `bool`, `str`, and `NoneType` (`None`).",
                "`int` has arbitrary precision (no fixed 32-bit/64-bit overflow). `float` uses binary floating-point, so some decimal fractions like `0.1 + 0.2` are approximations.",
                "`bool` (`True`, `False`) is a subtype of `int` (`True == 1`, `False == 0`). `None` represents the absence of a value or a missing result.",
            ],
            analogy="Types are like unit labels on measurements — knowing something is a whole count (`int`) vs an approximate ratio (`float`) vs text (`str`) vs 'no measurement recorded' (`None`) prevents nonsensical math.",
            syntax_variations=[
                {"label": "Scalar Types", "code": "count = 12\nprice = 49.95\nratio = 2 + 3j\nis_ready = True\nname = 'Tamil'\nresult = None"},
            ],
            tables=[
                {
                    "title": "Core Built-in Types (Handbook Table)",
                    "headers": ["Type", "Example", "Meaning"],
                    "rows": [
                        ["int", "42, -7, 0", "Whole numbers; Python integers can grow beyond fixed 32-bit or 64-bit ranges."],
                        ["float", "3.14, -0.5", "Floating-point numbers; some decimal fractions are approximations."],
                        ["complex", "2 + 3j", "Complex numbers with real and imaginary parts."],
                        ["bool", "True, False", "Boolean truth values. bool is a subtype of int."],
                        ["str", '"hello"', "Immutable Unicode text."],
                        ["NoneType", "None", "Represents the absence of a value or a missing result."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Inspecting all six core types",
                    "code": "count = 12\nprice = 49.95\nratio = 2 + 3j\nis_ready = True\nname = \"Tamil\"\nresult = None\nprint(type(count), type(price), type(ratio))\nprint(type(is_ready), type(name), type(result))",
                    "expected_output": "<class 'int'> <class 'float'> <class 'complex'>\n<class 'bool'> <class 'str'> <class 'NoneType'>",
                    "line_by_line": [
                        {"line": "ratio = 2 + 3j", "explanation": "Python natively supports complex literals using `j`."},
                        {"line": "result = None", "explanation": "`None` is the single instance of `NoneType`."},
                    ],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch02-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Compute `2 ** 100` and check `isinstance(True, int)` to see arbitrary-precision ints and bool inheritance.",
                    "starter_code": "# print 2 ** 100 and isinstance(True, int)\n",
                    "hints": ["Use `print(2 ** 100)`.", "Use `isinstance(True, int)`."],
                    "solution": "print(2 ** 100)\nprint(isinstance(True, int))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch02-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Print the sum of `[True, False, True, True]` and explain why it equals `3`.",
                    "starter_code": "flags = [True, False, True, True]\n",
                    "test_hint": "`bool` is a subclass of `int`.",
                    "solution": "flags = [True, False, True, True]\nprint(sum(flags))  # 3 because True == 1 and False == 0",
                }
            ],
            assessment_items=[
                {
                    "id": "ch02-t01-q1",
                    "type": "concept",
                    "prompt": "Which statement about Python `int` and `bool` is true?",
                    "options": [
                        "Python `int` overflows at 2^31 - 1.",
                        "`bool` is a subtype of `int`.",
                        "`None` is equal to `0`.",
                        "`float` stores every base-10 fraction exactly.",
                    ],
                    "answer_index": 1,
                    "explanation": "`bool` inherits from `int`, and Python integers grow arbitrarily large.",
                },
                {
                    "id": "ch02-t01-q2",
                    "type": "output",
                    "prompt": "What does `type(None).__name__` return?",
                    "options": ["'None'", "'null'", "'NoneType'", "'void'"],
                    "answer_index": 2,
                    "explanation": "`None` is an instance of `NoneType`.",
                },
            ],
        ),
        _unit(
            title="2.2 Type conversion",
            summary="Convert explicitly between numbers, strings, booleans, and collections — and recognize lossy truncation like `int(3.9) == 3`.",
            why_it_exists="Data from files, APIs, and `input()` arrives as strings. Explicit conversion turns raw text into the right type so operations behave predictably.",
            concept_paragraphs=[
                "Conversion constructors create a new value of the target type when valid. Conversion is not always lossless: `int(3.9)` **truncates** toward zero (`3`) rather than rounding.",
                "`bool(x)` converts empty collections and `0` to `False`, and non-empty / non-zero values to `True`.",
                "`set([1, 1, 2])` strips duplicates while constructing a set.",
            ],
            analogy="Converting types is like translating units or formats: converting a photo from RAW to JPEG works, though some precision can be lost (`int(3.9) -> 3`).",
            syntax_variations=[
                {"label": "Common Conversions", "code": "int('25')      # 25\nint(3.9)       # 3 (truncates!)\nfloat('2.5')   # 2.5\nstr(25)        # '25'\nbool([])       # False\nset([1, 1, 2]) # {1, 2}"},
            ],
            tables=[
                {
                    "title": "Type Conversion Functions (Handbook Table)",
                    "headers": ["Function", "Example", "Result / behaviour"],
                    "rows": [
                        ["int(x)", 'int("25")', "25; int(3.9) gives 3."],
                        ["float(x)", 'float("2.5")', "2.5."],
                        ["str(x)", "str(25)", '"25".'],
                        ["bool(x)", "bool([])", "False for an empty list; True for a non-empty list."],
                        ["complex(x)", "complex(2, 3)", "2 + 3j."],
                        ["list(x)", 'list("cat")', '["c", "a", "t"].'],
                        ["tuple(x)", "tuple([1, 2])", "(1, 2)."],
                        ["set(x)", "set([1, 1, 2])", "{1, 2}; duplicates are removed."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Explicit conversions in action",
                    "code": "text = \"42\"\nnumber = int(text)\nprice = float(\"19.99\")\nmessage = str(number) + \" items\"\nprint(number + 8)  # 50\nprint(message)     # 42 items\nprint(int(3.9))    # 3 (truncated)",
                    "expected_output": "50\n42 items\n3",
                    "line_by_line": [
                        {"line": "number = int(text)", "explanation": "Converts string '42' to int 42."},
                        {"line": "int(3.9)", "explanation": "Drops `.9` toward zero instead of rounding to 4."},
                    ],
                }
            ],
            common_mistakes=[
                {
                    "title": "Calling `int('3.9')` directly",
                    "wrong": "n = int('3.9')  # ValueError!",
                    "right": "n = int(float('3.9'))  # 3",
                    "explanation": "`int()` cannot parse a decimal string directly; convert through `float()` first.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch02-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Convert `raw = ['1', '2', '2', '3']` into a set of integers and print it.",
                    "starter_code": "raw = ['1', '2', '2', '3']\n",
                    "hints": ["Convert each item with `int(x)`.", "Wrap in `set(...)`."],
                    "solution": "raw = ['1', '2', '2', '3']\nprint(set(int(x) for x in raw))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch02-t02-i1",
                    "difficulty": "medium",
                    "prompt": "Given `s = '12.7'`, convert it to a float, round it with `round()`, and compare with `int(float(s))`.",
                    "starter_code": "s = '12.7'\n",
                    "test_hint": "`round(12.7)` is 13; `int(12.7)` is 12.",
                    "solution": "s = '12.7'\nf = float(s)\nprint(round(f), int(f))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch02-t02-q1",
                    "type": "output",
                    "prompt": "What does `int(3.9)` evaluate to?",
                    "options": ["4", "3", "3.0", "ValueError"],
                    "answer_index": 1,
                    "explanation": "`int()` truncates the fractional part rather than rounding.",
                },
                {
                    "id": "ch02-t02-q2",
                    "type": "output",
                    "prompt": "What does `bool('False')` evaluate to?",
                    "options": ["False", "True", "None", "Error"],
                    "answer_index": 1,
                    "explanation": "`'False'` is a non-empty string, so its truth value is `True`!",
                },
            ],
        ),
        _unit(
            title="2.3 Input and output",
            summary="Read user text safely with `input()`, convert before math, and output cleanly with `print()` and f-strings.",
            why_it_exists="Programs need to interact with humans and test harnesses cleanly without type bugs caused by forgetting that `input()` always returns `str`.",
            concept_paragraphs=[
                "`input()` reads one line from standard input and **always returns a string**. Convert it (`int(...)` / `float(...)`) before numeric math.",
                "`print()` displays values separated by spaces (configurable via `sep=`) and ending with a newline (configurable via `end=`). f-strings (`f'...'`) are the clearest formatting style.",
            ],
            analogy="Think of `input()` as a mailbox that always hands you a written note on paper (`str`) — even if someone wrote '19' on it, you must read it as a number before adding 1.",
            syntax_variations=[
                {"label": "I/O Pattern", "code": "name = input('Your name: ')\nage = int(input('Your age: '))\nprint(f'Next year you will be {age + 1}.')"},
            ],
            demos=[
                {
                    "title": "Reading & formatting input",
                    "code": "name = \"Asha\"\nage = 19\nprint(\"Hello\", name)\nprint(f\"Next year you will be {age + 1}.\")\nprint(f\"Price: {19.5:.2f}\")",
                    "expected_output": "Hello Asha\nNext year you will be 20.\nPrice: 19.50",
                    "line_by_line": [
                        {"line": "print('Hello', name)", "explanation": "Multiple args are joined by a single space by default."},
                        {"line": "f'{19.5:.2f}'", "explanation": "Formats floating-point number to 2 decimal places."},
                    ],
                }
            ],
            common_mistakes=[
                {
                    "title": "Treating `input()` as an integer",
                    "wrong": "age = input('Age: ')\nprint(age + 1)  # TypeError: can only concatenate str",
                    "right": "age = int(input('Age: '))\nprint(age + 1)",
                    "explanation": "`input('Age: ')` returns text like `'19'`, never an `int`.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch02-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Format `item = 'Book'` and `cost = 14.5` into `'Book: $14.50'` using an f-string.",
                    "starter_code": "item = 'Book'\ncost = 14.5\n",
                    "hints": ["Use `:.2f` inside the braces."],
                    "solution": "item = 'Book'\ncost = 14.5\nprint(f'{item}: ${cost:.2f}')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch02-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Given `raw = '12 20 30'`, split and convert into integers and print their sum.",
                    "starter_code": "raw = '12 20 30'\n",
                    "test_hint": "Combine `.split()` and `map(int, ...)`.",
                    "solution": "raw = '12 20 30'\nprint(sum(map(int, raw.split())))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch02-t03-q1",
                    "type": "concept",
                    "prompt": "What type does `input('Enter a number: ')` return if the user types `42`?",
                    "options": ["int", "float", "str", "bytes"],
                    "answer_index": 2,
                    "explanation": "`input()` always returns a `str`.",
                }
            ],
        ),
        _unit(
            title="2.4 Useful formatting patterns",
            summary="Use f-string format specifiers (`:.2f`, `:,`, `:.1%`, `!r`) to display precise, debug-friendly output.",
            why_it_exists="Clean formatting eliminates manual string slicing and reveals invisible characters during debugging (`!r`).",
            concept_paragraphs=[
                "f-strings support format specs after a colon (`:`) and conversion flags after `!`.",
                "In debugging, `!r` calls `repr()` so quotes and whitespace become visible — essential when diagnosing `'hello '` vs `'hello'`.",
            ],
            analogy="Format specifiers are presentation templates — the underlying number stays exact while the display adopts commas, percentages, or fixed decimals.",
            syntax_variations=[
                {"label": "Handbook Patterns", "code": "f'{value}'\nf'{price:.2f}'\nf'{count:,}'\nf'{ratio:.1%}'\nf'{name!r}'"},
            ],
            tables=[
                {
                    "title": "Useful Formatting Patterns (Handbook Table)",
                    "headers": ["Pattern", "Meaning"],
                    "rows": [
                        ['f"{value}"', "Insert a value into text."],
                        ['f"{price:.2f}"', "Display two digits after the decimal point."],
                        ['f"{count:,}"', "Add thousands separators."],
                        ['f"{ratio:.1%}"', "Display a ratio as a percentage."],
                        ['f"{name!r}"', "Display the repr() form of a value."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "All five formatting patterns",
                    "code": "price = 1234.5\ncount = 1000000\nratio = 0.873\nname = \"hi \"\nprint(f\"{price:.2f}\")\nprint(f\"{count:,}\")\nprint(f\"{ratio:.1%}\")\nprint(f\"{name!r}\")",
                    "expected_output": "1234.50\n1,000,000\n87.3%\n'hi '",
                    "line_by_line": [
                        {"line": "f'{name!r}'", "explanation": "Shows surrounding quotes so trailing whitespace is obvious."},
                    ],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch02-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Print `population = 8123456` with commas and `accuracy = 0.946` as a percentage with 1 decimal place.",
                    "starter_code": "population = 8123456\naccuracy = 0.946\n",
                    "hints": ["Use `:,` and `:.1%`."],
                    "solution": "population = 8123456\naccuracy = 0.946\nprint(f'{population:,} | {accuracy:.1%}')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch02-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Use `!r` in an f-string to visibly reveal a tab character in `s = 'a\\tb'`.",
                    "starter_code": "s = 'a\\tb'\n",
                    "test_hint": "`print(f'{s!r}')` prints `'a\\tb'` literally.",
                    "solution": "s = 'a\\tb'\nprint(f'{s!r}')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch02-t04-q1",
                    "type": "output",
                    "prompt": "What does `f'{0.256:.1%}'` produce?",
                    "options": ["'0.3%'", "'25.6%'", "'26%'", "'25.60%'"],
                    "answer_index": 1,
                    "explanation": "`.1%` multiplies by 100 and formats to one decimal place with `%`.",
                }
            ],
        ),
    ],
    "py-ch03-operators-truthiness": [
        _unit(
            title="3.1 Arithmetic operators",
            summary="Master all 7 arithmetic operators including true division `/`, floor division `//`, modulo `%`, and exponentiation `**`.",
            why_it_exists="Knowing the exact difference between `/` (`float`), `//` (floor toward -∞), and `%` (remainder) prevents off-by-one and indexing bugs across DSA problems.",
            concept_paragraphs=[
                "In Python, `/` is ALWAYS true division returning a `float` (even `6 / 2 == 3.0`). Use `//` for integer floor division when computing midpoints or bucket indices.",
                "Notice Python's `//` floors toward negative infinity (`-7 // 2 == -4`, NOT `-3`), and `%` always preserves the sign of the divisor.",
            ],
            analogy="Think of `/` as cutting a cake with decimals, `//` as counting how many whole slices fit, and `%` as what's left over on the plate.",
            syntax_variations=[
                {"label": "7 Arithmetic Operators", "code": "7 + 2   # 9\n7 - 2   # 5\n7 * 2   # 14\n7 / 2   # 3.5\n7 // 2  # 3\n7 % 2   # 1\n2 ** 3  # 8"},
            ],
            tables=[
                {
                    "title": "Arithmetic Operators (Handbook Table)",
                    "headers": ["Operator", "Meaning", "Example"],
                    "rows": [
                        ["+", "Addition", "7 + 2 -> 9"],
                        ["-", "Subtraction", "7 - 2 -> 5"],
                        ["*", "Multiplication", "7 * 2 -> 14"],
                        ["/", "True division", "7 / 2 -> 3.5"],
                        ["//", "Floor division", "7 // 2 -> 3"],
                        ["%", "Remainder", "7 % 2 -> 1"],
                        ["**", "Exponentiation", "2 ** 3 -> 8"],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Division vs floor division vs modulo",
                    "code": "print(7 / 2, 7 // 2, 7 % 2)\nprint(-7 // 2, -7 % 2)\nprint(2 ** 10)",
                    "expected_output": "3.5 3 1\n-4 1\n1024",
                    "line_by_line": [
                        {"line": "-7 // 2", "explanation": "Floors toward negative infinity: -3.5 -> -4."},
                        {"line": "-7 % 2", "explanation": "Matches divisor sign (+): `-4 * 2 + 1 == -7`."},
                    ],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch03-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Convert `total_minutes = 135` into `hours` and `minutes` using `//` and `%`.",
                    "starter_code": "total_minutes = 135\n",
                    "hints": ["`hours = total_minutes // 60`", "`minutes = total_minutes % 60`"],
                    "solution": "total_minutes = 135\nhours = total_minutes // 60\nminutes = total_minutes % 60\nprint(hours, minutes)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch03-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Use `//` and `%` to extract the last digit and tens digit of `n = 482`.",
                    "starter_code": "n = 482\n",
                    "test_hint": "Last digit is `n % 10`; tens digit is `(n // 10) % 10`.",
                    "solution": "n = 482\nprint(n % 10, (n // 10) % 10)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch03-t01-q1",
                    "type": "output",
                    "prompt": "What does `6 / 2` return in Python 3?",
                    "options": ["3 (int)", "3.0 (float)", "2", "Error"],
                    "answer_index": 1,
                    "explanation": "`/` is true division and always returns a `float`.",
                },
                {
                    "id": "ch03-t01-q2",
                    "type": "output",
                    "prompt": "What does `-7 // 2` evaluate to?",
                    "options": ["-3", "-4", "-3.5", "3"],
                    "answer_index": 1,
                    "explanation": "`//` floors toward negative infinity.",
                },
            ],
        ),
        _unit(
            title="3.2 Comparison and logical operators",
            summary="Use chained comparisons (`5 <= x <= 20`) and understand how `and` / `or` short-circuit and return operands.",
            why_it_exists="Short-circuiting lets you guard unsafe accesses (`if items and items[0] == 'ready':`) cleanly in one line without `IndexError`.",
            concept_paragraphs=[
                "Python supports mathematical **chained comparisons** like `5 <= x <= 20`, equivalent to `(5 <= x) and (x <= 20)` without evaluating `x` twice.",
                "`and` and `or` **short-circuit** — evaluation stops as soon as the final truth value is determined. Crucially, they **return one of their operands**, not necessarily `True` or `False`.",
            ],
            analogy="Short-circuiting is like a security checklist: with `and`, if the first gate fails, you don't bother checking the second gate.",
            syntax_variations=[
                {"label": "Chaining & Fallback", "code": "5 <= x <= 20\nuser = username or 'Guest'\nif items and items[0] == 'ready':\n    print('Ready')"},
            ],
            demos=[
                {
                    "title": "Short-circuiting and operand return",
                    "code": "x = 12\nprint(5 <= x <= 20)\nusername = \"admin\"\nuser = username or \"Guest\"\nprint(user)\nitems = []\nif items and items[0] == \"ready\":\n    print(\"Ready\")\nprint(\"Safe!\")",
                    "expected_output": "True\nadmin\nSafe!",
                    "line_by_line": [
                        {"line": "username or 'Guest'", "explanation": "`'admin'` is truthy so `or` stops and returns `'admin'`."},
                        {"line": "if items and items[0] == 'ready':", "explanation": "`items` is empty (falsy), so `items[0]` is NEVER evaluated (no IndexError)."},
                    ],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch03-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Using `or`, set `display` to `raw_name` if truthy, otherwise `'Anonymous'`.",
                    "starter_code": "raw_name = ''\n",
                    "hints": ["`display = raw_name or 'Anonymous'`"],
                    "solution": "raw_name = ''\ndisplay = raw_name or 'Anonymous'\nprint(display)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch03-t02-i1",
                    "difficulty": "medium",
                    "prompt": "Safely check if `nums` is non-empty AND its first item is positive without causing `IndexError` when `nums = []`.",
                    "starter_code": "nums = []\n",
                    "test_hint": "Guard `nums[0] > 0` with `nums and ...`.",
                    "solution": "nums = []\nprint(bool(nums and nums[0] > 0))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch03-t02-q1",
                    "type": "output",
                    "prompt": "What does `'' or 'Guest'` return?",
                    "options": ["True", "False", "''", "'Guest'"],
                    "answer_index": 3,
                    "explanation": "`''` is falsy, so `or` evaluates and returns its second operand `'Guest'`.",
                },
                {
                    "id": "ch03-t02-q2",
                    "type": "output",
                    "prompt": "Why does `[] and [][0]` NOT raise `IndexError`?",
                    "options": [
                        "`[]` silently returns `None` on index 0.",
                        "`and` short-circuits when the left operand is falsy.",
                        "Python ignores errors inside `and`.",
                        "It actually does raise `IndexError`.",
                    ],
                    "answer_index": 1,
                    "explanation": "Because `[]` is falsy, `and` returns `[]` immediately without evaluating `[][0]`.",
                },
            ],
        ),
        _unit(
            title="3.3 Assignment and augmented assignment",
            summary="Use `+=`, `-=`, `*=`, `//=` cleanly for counters, accumulators, and running state.",
            why_it_exists="Augmented assignments express state updates concisely and avoid repeating long variable names.",
            concept_paragraphs=[
                "Augmented assignment (`score += 5`) updates a binding concisely. Note a subtle distinction for mutable objects: `lst += [4]` mutates `lst` in place via `__iadd__`, whereas `lst = lst + [4]` builds a brand-new list.",
            ],
            analogy="It's shorthand for 'update the tally on this scoreboard by adding 5'.",
            syntax_variations=[
                {"label": "Augmented Assignment", "code": "score = 10\nscore += 5\nscore *= 2\nscore -= 3"},
            ],
            demos=[
                {
                    "title": "Running score updates",
                    "code": "score = 10\nscore += 5\nscore *= 2\nscore -= 3\nprint(score)",
                    "expected_output": "27",
                    "line_by_line": [{"line": "score *= 2", "explanation": "Multiplies 15 by 2 -> 30, then subtracts 3 -> 27."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch03-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Start `balance = 100`, add `50`, subtract `20`, and double it using augmented assignment.",
                    "starter_code": "balance = 100\n",
                    "hints": ["Use `+=`, `-=`, `*=`."],
                    "solution": "balance = 100\nbalance += 50\nbalance -= 20\nbalance *= 2\nprint(balance)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch03-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Sum `[10, 20, 30]` using a loop and `+=`.",
                    "starter_code": "total = 0\nfor x in [10, 20, 30]:\n    pass\n",
                    "test_hint": "Replace `pass` with `total += x`.",
                    "solution": "total = 0\nfor x in [10, 20, 30]:\n    total += x\nprint(total)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch03-t03-q1",
                    "type": "output",
                    "prompt": "What does `n = 4; n **= 3; print(n)` output?",
                    "options": ["12", "64", "81", "7"],
                    "answer_index": 1,
                    "explanation": "4 raised to the 3rd power is 64.",
                }
            ],
        ),
        _unit(
            title="3.4 Membership and identity (in, is, is None)",
            summary="Always use `==` for value equality, `is` for object identity, `is None` for None checks, and `in` for membership.",
            why_it_exists="Confusing `is` with `==` causes baffling intermittent bugs with strings and integers due to interpreter caching.",
            concept_paragraphs=[
                "`in` checks membership (fast `O(1)` avg on sets/dicts, `O(n)` on lists/strings).",
                "`==` asks 'do these objects have equal contents?'. `is` asks 'are these literally the exact same object in memory?' Always check `None` using `is None` / `is not None`.",
            ],
            analogy="Two identical twins wear the same shirt (`==` is True), yet they are two distinct people (`is` is False).",
            syntax_variations=[
                {"label": "Identity vs Equality", "code": "first = [1, 2]\nsecond = [1, 2]\nfirst == second  # True\nfirst is second  # False\nif value is None: ..."},
            ],
            demos=[
                {
                    "title": "`in`, `==`, `is`, and `is None`",
                    "code": "letters = [\"a\", \"b\", \"c\"]\nprint(\"b\" in letters)\nfirst = [1, 2]\nsecond = [1, 2]\nprint(first == second)\nprint(first is second)\nvalue = None\nprint(value is None)",
                    "expected_output": "True\nTrue\nFalse\nTrue",
                    "line_by_line": [{"line": "first is second", "explanation": "Two separate list literals create two distinct objects -> False."}],
                }
            ],
            common_mistakes=[
                {
                    "title": "Using `is` to compare values",
                    "wrong": "if count is 1000: ...",
                    "right": "if count == 1000: ...",
                    "explanation": "Use `==` for value comparison; reserve `is` for `None` or explicit identity checks.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch03-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Check whether `'b'` is in `['a', 'b', 'c']` and whether `x = None` is `None`.",
                    "starter_code": "letters = ['a', 'b', 'c']\nx = None\n",
                    "hints": ["Use `in` and `is None`."],
                    "solution": "letters = ['a', 'b', 'c']\nx = None\nprint('b' in letters, x is None)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch03-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Construct two distinct dicts with equal content and print both `==` and `is`.",
                    "starter_code": "# create d1 and d2\n",
                    "test_hint": "`d1 == d2` should be `True`, `d1 is d2` should be `False`.",
                    "solution": "d1 = {'a': 1}\nd2 = {'a': 1}\nprint(d1 == d2, d1 is d2)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch03-t04-q1",
                    "type": "concept",
                    "prompt": "What is the idiomatic Python check for `None`?",
                    "options": ["if x == None:", "if x is None:", "if x === None:", "if bool(x) == False:"],
                    "answer_index": 1,
                    "explanation": "`None` is a singleton, so `is None` is idiomatic and cannot be fooled by custom `__eq__` methods.",
                }
            ],
        ),
        _unit(
            title="3.5 Truthy and falsy values",
            summary="Memorize Python's truthiness rules so conditions like `if not items:` read naturally and stay bug-free.",
            why_it_exists="Idiomatic Python checks emptiness with `if not items:` instead of verbose `if len(items) == 0:` — knowing falsy values avoids accidentally rejecting `0` or `''`.",
            concept_paragraphs=[
                "Any object can be tested in `if`, `while`, or boolean logic. Empty containers and zero numbers are **falsy**; non-empty containers and non-zero numbers are **truthy**.",
                "Watch out when `0` is a VALID input! Check `if x is not None:` instead of `if x:` whenever `0` or `''` should still be accepted.",
            ],
            analogy="Empty boxes are falsy; boxes with anything inside are truthy.",
            syntax_variations=[
                {"label": "Idiomatic Emptiness Check", "code": "items = []\nif not items:\n    print('Empty collection')"},
            ],
            tables=[
                {
                    "title": "Truthy and Falsy Values (Handbook Table)",
                    "headers": ["Usually falsy", "Usually truthy"],
                    "rows": [
                        ["False, None, 0, 0.0, 0j", "Non-zero numbers"],
                        ['"" (empty string)', "Non-empty strings"],
                        ["[] and () (empty sequences)", "Non-empty sequences"],
                        ["{} and set() (empty collections)", "Non-empty dictionaries and sets"],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Testing truthiness across types",
                    "code": "samples = [0, 1, \"\", \"ok\", [], [0], {}, None]\nprint([bool(s) for s in samples])",
                    "expected_output": "[False, True, False, True, False, True, False, False]",
                    "line_by_line": [{"line": "bool([0])", "explanation": "A list containing `0` is NON-EMPTY, so it is `True`!"}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch03-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Print `'Valid zero'` if `val = 0` is not `None`, contrasting with `if val:`.",
                    "starter_code": "val = 0\n",
                    "hints": ["Use `if val is not None:`."],
                    "solution": "val = 0\nif val is not None:\n    print('Valid zero')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch03-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Filter only truthy values from `[0, '', None, 'hi', [], [1], False, True]`.",
                    "starter_code": "vals = [0, '', None, 'hi', [], [1], False, True]\n",
                    "test_hint": "Try `[v for v in vals if v]`.",
                    "solution": "vals = [0, '', None, 'hi', [], [1], False, True]\nprint([v for v in vals if v])",
                }
            ],
            assessment_items=[
                {
                    "id": "ch03-t05-q1",
                    "type": "output",
                    "prompt": "What is `bool([0])`?",
                    "options": ["False", "True", "0", "Error"],
                    "answer_index": 1,
                    "explanation": "`[0]` has length 1 (non-empty), so its truth value is `True`.",
                }
            ],
        ),
        _unit(
            title="3.6 Bitwise operators",
            summary="Understand `&`, `|`, `^`, `~`, `<<`, and `>>` on binary representations before tackling bit-manipulation DSA problems.",
            why_it_exists="Bitwise operators underpin flags, masks, fast powers of 2, XOR cancellation tricks, and low-level protocols.",
            concept_paragraphs=[
                "Bitwise operators act on the binary representation of integers bit by bit.",
                "Remember in Python's arbitrary-precision two's-complement model, `~x == -(x + 1)`, so `~6 == -7`.",
            ],
            analogy="Imagine two rows of light switches (`1` = on, `0` = off): `&` turns a bulb on only if both switches are on, `|` if either is on, `^` if they differ.",
            syntax_variations=[
                {"label": "Bitwise Ops", "code": "6 & 3   # 2 (010)\n6 | 3   # 7 (111)\n6 ^ 3   # 5 (101)\n~6      # -7\n3 << 1  # 6\n8 >> 1  # 4"},
            ],
            tables=[
                {
                    "title": "Bitwise Operators (Handbook Table)",
                    "headers": ["Operator", "Meaning", "Example"],
                    "rows": [
                        ["&", "Bitwise AND", "6 & 3 -> 2"],
                        ["|", "Bitwise OR", "6 | 3 -> 7"],
                        ["^", "Bitwise XOR", "6 ^ 3 -> 5"],
                        ["~", "Bitwise NOT", "~6 -> -7 in Python integer semantics"],
                        ["<<", "Left shift", "3 << 1 -> 6"],
                        [">>", "Right shift", "8 >> 1 -> 4"],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Binary arithmetic with masks and shifts",
                    "code": "number = 6  # Binary: 110\nmask = 3    # Binary: 011\nprint(number & mask)  # 2 (010)\nprint(number | mask)  # 7 (111)\nprint(number ^ mask)  # 5 (101)\nprint(3 << 1)         # 6\nprint(8 >> 1)         # 4\nprint(~6)             # -7",
                    "expected_output": "2\n7\n5\n6\n4\n-7",
                    "line_by_line": [{"line": "3 << 1", "explanation": "Shifts bits left by 1 (equivalent to multiplying by 2)."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch03-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Check whether `n = 13` is odd using `& 1`.",
                    "starter_code": "n = 13\n",
                    "hints": ["`n & 1` is `1` for odd numbers and `0` for even."],
                    "solution": "n = 13\nprint((n & 1) == 1)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch03-t06-i1",
                    "difficulty": "medium",
                    "prompt": "Compute `1 << 5` (2^5) and `5 ^ 5` and print both.",
                    "starter_code": "# bitwise expressions\n",
                    "test_hint": "`x ^ x` is always 0.",
                    "solution": "print(1 << 5, 5 ^ 5)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch03-t06-q1",
                    "type": "output",
                    "prompt": "What does `6 ^ 3` return?",
                    "options": ["2", "5", "7", "9"],
                    "answer_index": 1,
                    "explanation": "`110 ^ 011 = 101`, which is 5.",
                }
            ],
        ),
    ],
    "py-ch04-control-flow": [
        _unit(
            title="4.1 if, elif and else",
            summary="Structure clear top-to-bottom conditional chains where only the first matching branch executes.",
            why_it_exists="Programs must react differently to different inputs while keeping branching readable and bug-free.",
            concept_paragraphs=[
                "Conditions are evaluated top to bottom. The **first matching branch runs** and all later `elif`/`else` branches are skipped.",
                "Prefer flat `if`/`elif`/`else` chains over deeply nested `if` statements when possible.",
            ],
            analogy="Like sorting mail into labelled slots — once a letter drops into the first matching slot, it never checks the remaining slots.",
            syntax_variations=[
                {"label": "Branch Chain", "code": "if temperature >= 35:\n    advice = 'Very hot'\nelif temperature >= 25:\n    advice = 'Warm'\nelse:\n    advice = 'Cool'"},
            ],
            demos=[
                {
                    "title": "Temperature classifier",
                    "code": "temperature = 28\nif temperature >= 35:\n    advice = \"Very hot\"\nelif temperature >= 25:\n    advice = \"Warm\"\nelse:\n    advice = \"Cool\"\nprint(advice)",
                    "expected_output": "Warm",
                    "line_by_line": [{"line": "elif temperature >= 25:", "explanation": "Checked only because `28 >= 35` was False. Matches True -> 'Warm'."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Write an `if/elif/else` chain mapping `score = 78` to grade A (>=90), B (>=75), C (>=50), or F.",
                    "starter_code": "score = 78\n",
                    "hints": ["Order conditions from highest threshold downward."],
                    "solution": "score = 78\nif score >= 90:\n    grade = 'A'\nelif score >= 75:\n    grade = 'B'\nelif score >= 50:\n    grade = 'C'\nelse:\n    grade = 'F'\nprint(grade)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Classify `n = -4` as `'Positive'`, `'Negative'`, or `'Zero'`.",
                    "starter_code": "n = -4\n",
                    "test_hint": "Use three branches.",
                    "solution": "n = -4\nif n > 0:\n    print('Positive')\nelif n < 0:\n    print('Negative')\nelse:\n    print('Zero')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t01-q1",
                    "type": "output",
                    "prompt": "What prints if `x = 10`?\n```python\nif x > 5:\n    print('A')\nelif x > 8:\n    print('B')\n```",
                    "options": ["A", "B", "A and B", "Nothing"],
                    "answer_index": 0,
                    "explanation": "Only the first matching branch (`x > 5`) runs; `elif x > 8` is skipped.",
                }
            ],
        ),
        _unit(
            title="4.2 for loops and range()",
            summary="Iterate over any iterable and control numeric sequences with `range(start, stop, step)`.",
            why_it_exists="`for` loops eliminate manual index errors when walking collections or generating numeric ranges.",
            concept_paragraphs=[
                "A `for` loop iterates over any iterable: list, string, tuple, dict, set, file, or `range`.",
                "`range(stop)` yields `0` through `stop - 1` (stop is ALWAYS excluded). `range(start, stop, step)` supports custom steps including negative steps.",
            ],
            analogy="`range(2, 10, 2)` is a ticket dispenser starting at 2, jumping by 2, and stopping right *before* 10.",
            syntax_variations=[
                {"label": "range forms", "code": "range(5)          # 0, 1, 2, 3, 4\nrange(2, 10, 2)   # 2, 4, 6, 8\nrange(5, 0, -1)   # 5, 4, 3, 2, 1"},
            ],
            demos=[
                {
                    "title": "Iterating ranges",
                    "code": "for number in range(5):\n    print(number, end=\" \")\nprint()\nfor number in range(2, 10, 2):\n    print(number, end=\" \")\nprint()",
                    "expected_output": "0 1 2 3 4 \n2 4 6 8 ",
                    "line_by_line": [{"line": "range(2, 10, 2)", "explanation": "Stops before 10, yielding 2, 4, 6, 8."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Print even numbers from 2 to 10 inclusive using `range()`.",
                    "starter_code": "# range stop is exclusive!\n",
                    "hints": ["Use `range(2, 11, 2)`."],
                    "solution": "for n in range(2, 11, 2):\n    print(n)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Print a countdown from 5 down to 1 using `range` with a negative step.",
                    "starter_code": "# countdown\n",
                    "test_hint": "`range(5, 0, -1)`.",
                    "solution": "for n in range(5, 0, -1):\n    print(n)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t02-q1",
                    "type": "output",
                    "prompt": "What does `list(range(1, 6, 2))` produce?",
                    "options": ["[1, 3, 5]", "[1, 3, 5, 6]", "[1, 2, 3, 4, 5]", "[2, 4, 6]"],
                    "answer_index": 0,
                    "explanation": "Starts at 1, steps by 2, stops before 6 -> `[1, 3, 5]`.",
                }
            ],
        ),
        _unit(
            title="4.3 while loops",
            summary="Repeat while a condition stays truthy — and always guarantee forward progress toward termination.",
            why_it_exists="Use `while` when you don't know upfront how many iterations are needed (convergence, pointer convergence, queue draining).",
            concept_paragraphs=[
                "A `while` loop checks its condition before every iteration. Make sure something inside the loop moves the condition toward falsy to avoid infinite loops.",
            ],
            analogy="Keep stirring the soup *while* it isn't boiling yet.",
            syntax_variations=[
                {"label": "Countdown", "code": "remaining = 3\nwhile remaining > 0:\n    print(remaining)\n    remaining -= 1"},
            ],
            demos=[
                {
                    "title": "Countdown loop",
                    "code": "remaining = 3\nwhile remaining > 0:\n    print(remaining)\n    remaining -= 1\nprint(\"Go!\")",
                    "expected_output": "3\n2\n1\nGo!",
                    "line_by_line": [{"line": "remaining -= 1", "explanation": "Moves state closer to `remaining == 0` so the loop terminates."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Halve `n = 64` using `//=` until `n == 1`, printing each step.",
                    "starter_code": "n = 64\n",
                    "hints": ["`while n > 1:` and `n //= 2`."],
                    "solution": "n = 64\nwhile n > 1:\n    print(n)\n    n //= 2\nprint(n)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t03-i1",
                    "difficulty": "medium",
                    "prompt": "Count the number of digits in `num = 49201` using a `while` loop and `// 10`.",
                    "starter_code": "num = 49201\n",
                    "test_hint": "Loop while `num > 0`, dividing by 10 each step.",
                    "solution": "num = 49201\ncount = 0\nwhile num > 0:\n    count += 1\n    num //= 10\nprint(count)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t03-q1",
                    "type": "concept",
                    "prompt": "What causes an infinite `while` loop?",
                    "options": [
                        "Using a `for` loop inside it",
                        "Forgetting to update state so the condition never becomes falsy",
                        "Using `range()`",
                        "Printing inside the loop",
                    ],
                    "answer_index": 1,
                    "explanation": "If nothing alters the condition toward False (and there is no `break`), the loop runs forever.",
                }
            ],
        ),
        _unit(
            title="4.4 break, continue and pass",
            summary="Control loop flow cleanly: exit early with `break`, skip one iteration with `continue`, leave placeholders with `pass`.",
            why_it_exists="Loop controls let you avoid wasted work and keep loop bodies shallow and readable.",
            concept_paragraphs=[
                "`break` exits the innermost enclosing loop immediately. `continue` jumps to the next iteration of that loop. `pass` is a syntactically valid no-op placeholder.",
            ],
            analogy="`break` walks out of the meeting; `continue` skips the current agenda item; `pass` says 'TBD'.",
            syntax_variations=[
                {"label": "Loop Controls", "code": "for n in range(10):\n    if n == 2: continue\n    if n == 7: break\n    print(n)"},
            ],
            demos=[
                {
                    "title": "Skip 2, stop at 7",
                    "code": "for number in range(10):\n    if number == 2:\n        continue\n    if number == 7:\n        break\n    print(number, end=\" \")\nprint()",
                    "expected_output": "0 1 3 4 5 6 ",
                    "line_by_line": [{"line": "if number == 2: continue", "explanation": "Skips printing 2 and jumps to 3."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Loop `range(1, 8)`, skip multiples of 3 using `continue`, and print the rest.",
                    "starter_code": "for i in range(1, 8):\n    pass\n",
                    "hints": ["Use `if i % 3 == 0: continue`."],
                    "solution": "for i in range(1, 8):\n    if i % 3 == 0:\n        continue\n    print(i)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Find and print the first number in `[4, 7, 12, 15, 21]` divisible by 5 using `break`.",
                    "starter_code": "nums = [4, 7, 12, 15, 21]\n",
                    "test_hint": "Break immediately after printing 15.",
                    "solution": "nums = [4, 7, 12, 15, 21]\nfor n in nums:\n    if n % 5 == 0:\n        print(n)\n        break",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t04-q1",
                    "type": "output",
                    "prompt": "Which numbers print?\n```python\nfor i in range(5):\n    if i == 2:\n        continue\n    if i == 4:\n        break\n    print(i, end='')\n```",
                    "options": ["013", "0123", "0134", "01"],
                    "answer_index": 0,
                    "explanation": "2 is skipped and the loop breaks before printing 4 -> `013`.",
                }
            ],
        ),
        _unit(
            title="4.5 Nested loops",
            summary="Walk 2D grids and pairs with nested loops while recognizing how iterations multiply (`O(r * c)`).",
            why_it_exists="Matrices, multiplication tables, and brute-force pair checks all use nested loops — knowing their multiplicative cost helps you spot optimizations later.",
            concept_paragraphs=[
                "The inner loop completes its full cycle for every single iteration of the outer loop. An outer loop of `n` and inner loop of `n` performs `n * n` steps.",
            ],
            analogy="A clock's minute hand sweeps all 60 minutes for every single tick of the hour hand.",
            syntax_variations=[
                {"label": "Grid Coordinates", "code": "for row in range(3):\n    for col in range(4):\n        print(f'({row}, {col})', end=' ')\n    print()"},
            ],
            demos=[
                {
                    "title": "3x4 coordinate grid",
                    "code": "for row in range(3):\n    for column in range(4):\n        print(f\"({row}, {column})\", end=\" \")\n    print()",
                    "expected_output": "(0, 0) (0, 1) (0, 2) (0, 3) \n(1, 0) (1, 1) (1, 2) (1, 3) \n(2, 0) (2, 1) (2, 2) (2, 3) ",
                    "line_by_line": [{"line": "print()", "explanation": "Starts a new line after each finished row."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Print all unique unordered pairs `(i, j)` with `0 <= i < j < 4`.",
                    "starter_code": "for i in range(4):\n    pass\n",
                    "hints": ["Start inner loop at `range(i + 1, 4)`."],
                    "solution": "for i in range(4):\n    for j in range(i + 1, 4):\n        print((i, j))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t05-i1",
                    "difficulty": "medium",
                    "prompt": "Print a 3x3 multiplication table using nested loops.",
                    "starter_code": "# 1..3 times 1..3\n",
                    "test_hint": "Use `range(1, 4)` for both loops.",
                    "solution": "for r in range(1, 4):\n    print(' '.join(str(r * c) for c in range(1, 4)))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t05-q1",
                    "type": "output",
                    "prompt": "How many times does the inner body execute?\n```python\nfor i in range(3):\n    for j in range(5):\n        pass\n```",
                    "options": ["8", "15", "3", "5"],
                    "answer_index": 1,
                    "explanation": "3 * 5 = 15 total iterations.",
                }
            ],
        ),
        _unit(
            title="4.6 enumerate() and zip()",
            summary="Pair indices with items using `enumerate()` and walk multiple iterables in parallel using `zip()`.",
            why_it_exists="Replaces clumsy `for i in range(len(items)):` indexing with readable, bug-resistant Pythonic iteration.",
            concept_paragraphs=[
                "`enumerate(iterable, start=0)` yields `(index, value)` pairs.",
                "`zip(a, b)` walks iterables together and stops automatically when the **shortest** iterable ends.",
            ],
            analogy="`enumerate` numbers each line in a checklist; `zip` closes two rows of zipper teeth together side by side.",
            syntax_variations=[
                {"label": "enumerate & zip", "code": "for i, name in enumerate(names, start=1): ...\nfor name, mark in zip(names, marks): ..."},
            ],
            demos=[
                {
                    "title": "Numbered list & parallel pairing",
                    "code": "names = [\"Asha\", \"Bala\", \"Chen\"]\nfor index, name in enumerate(names, start=1):\n    print(index, name)\nmarks = [91, 84]\nfor name, mark in zip(names, marks):\n    print(f\"{name}: {mark}\")",
                    "expected_output": "1 Asha\n2 Bala\n3 Chen\nAsha: 91\nBala: 84",
                    "line_by_line": [{"line": "zip(names, marks)", "explanation": "Stops after 2 items because `marks` only has 2 elements ('Chen' is skipped)."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t06-g1",
                    "difficulty": "easy",
                    "prompt": "Pair `keys = ['a', 'b']` and `vals = [10, 20]` into a dictionary using `zip()`.",
                    "starter_code": "keys = ['a', 'b']\nvals = [10, 20]\n",
                    "hints": ["Pass `zip(keys, vals)` directly to `dict(...)`."],
                    "solution": "keys = ['a', 'b']\nvals = [10, 20]\nprint(dict(zip(keys, vals)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t06-i1",
                    "difficulty": "easy",
                    "prompt": "Print `'#1 -> x'`, `'#2 -> y'`, `'#3 -> z'` for `['x', 'y', 'z']` using `enumerate(start=1)`.",
                    "starter_code": "items = ['x', 'y', 'z']\n",
                    "test_hint": "Pass `start=1` to `enumerate`.",
                    "solution": "items = ['x', 'y', 'z']\nfor idx, ch in enumerate(items, start=1):\n    print(f'#{idx} -> {ch}')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t06-q1",
                    "type": "output",
                    "prompt": "What does `list(zip([1, 2, 3], ['a', 'b']))` return?",
                    "options": ["[(1,'a'), (2,'b'), (3,None)]", "[(1,'a'), (2,'b')]", "ValueError", "[(1,2,3), ('a','b')]"],
                    "answer_index": 1,
                    "explanation": "`zip()` stops when the shortest iterable runs out.",
                }
            ],
        ),
        _unit(
            title="4.7 Loop else",
            summary="Use Python's `for ... else` / `while ... else` to handle 'completed without hitting break' cleanly.",
            why_it_exists="Eliminates boilerplate `found = False` flags when searching through a collection.",
            concept_paragraphs=[
                "A loop's `else` clause executes **only if the loop finished normally without hitting `break`**. Think of it as `nobreak:`.",
            ],
            analogy="Search every drawer for the key (`for`); if you find it, yell 'Found!' and stop (`break`); if you finish all drawers with no luck (`else`), call a locksmith.",
            syntax_variations=[
                {"label": "Search without flag", "code": "for n in numbers:\n    if n == target:\n        print('Found')\n        break\nelse:\n    print('Not found')"},
            ],
            demos=[
                {
                    "title": "Searching with loop else",
                    "code": "numbers = [3, 7, 9]\ntarget = 5\nfor number in numbers:\n    if number == target:\n        print(\"Found\")\n        break\nelse:\n    print(\"Not found\")",
                    "expected_output": "Not found",
                    "line_by_line": [{"line": "else:", "explanation": "Runs because `target = 5` was never matched and `break` never executed."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch04-t07-g1",
                    "difficulty": "medium",
                    "prompt": "Write a prime check for `n = 17` using `for ... else` testing divisors `range(2, n)`.",
                    "starter_code": "n = 17\n",
                    "hints": ["If `n % d == 0`, print `'Not prime'` and `break`. Put `print('Prime')` in `else:`."],
                    "solution": "n = 17\nfor d in range(2, n):\n    if n % d == 0:\n        print('Not prime')\n        break\nelse:\n    print('Prime')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch04-t07-i1",
                    "difficulty": "easy",
                    "prompt": "Modify the demo above with `target = 7` and confirm `else:` is skipped.",
                    "starter_code": "numbers = [3, 7, 9]\ntarget = 7\n",
                    "test_hint": "Only `'Found'` should print.",
                    "solution": "numbers = [3, 7, 9]\ntarget = 7\nfor x in numbers:\n    if x == target:\n        print('Found')\n        break\nelse:\n    print('Not found')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch04-t07-q1",
                    "type": "concept",
                    "prompt": "When does a `for ... else` block run?",
                    "options": [
                        "Only when the loop body throws an exception.",
                        "Only when the loop finishes without executing `break`.",
                        "Only when the iterable is empty.",
                        "On every iteration after `continue`.",
                    ],
                    "answer_index": 1,
                    "explanation": "The `else` block runs if the loop finishes normally (including zero iterations) without hitting `break`.",
                }
            ],
        ),
    ],
    "py-ch05-strings": [
        _unit(
            title="5.1 Creating, indexing and slicing strings",
            summary="Master `sequence[start:stop:step]`, negative indices, and classic reversals like `text[::-1]`.",
            why_it_exists="Slicing extracts substrings, windows, prefixes, suffixes, and reversed text in one readable expression.",
            concept_paragraphs=[
                "A string (`str`) is an **immutable sequence of Unicode characters**.",
                "Slice format is `sequence[start:stop:step]`: `start` is **included**, `stop` is **excluded**. Negative indices count backward from the end (`-1` is the last character).",
            ],
            analogy="Imagine numbered train cars; slicing `[1:4]` uncouples cars 1, 2, and 3 (stopping right before car 4).",
            syntax_variations=[
                {"label": "Slice patterns", "code": "text = 'Python'\ntext[0]     # 'P'\ntext[-1]    # 'n'\ntext[1:4]   # 'yth'\ntext[:2]    # 'Py'\ntext[::2]   # 'Pto'\ntext[::-1]  # 'nohtyP'"},
            ],
            demos=[
                {
                    "title": "Indexing and slicing",
                    "code": "text = \"Python\"\nprint(text[0], text[-1])\nprint(text[1:4], text[:2])\nprint(text[::2], text[::-1])",
                    "expected_output": "P n\nyth Py\nPto nohtyP",
                    "line_by_line": [{"line": "text[::-1]", "explanation": "Step `-1` walks backward from end to start, returning a reversed copy."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch05-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Given `word = 'algorithm'`, print the first 4 letters, last 3 letters, and reversed string.",
                    "starter_code": "word = 'algorithm'\n",
                    "hints": ["`word[:4]`, `word[-3:]`, `word[::-1]`."],
                    "solution": "word = 'algorithm'\nprint(word[:4], word[-3:], word[::-1])",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch05-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Check whether `s = 'racecar'` is a palindrome using slicing.",
                    "starter_code": "s = 'racecar'\n",
                    "test_hint": "`s == s[::-1]`.",
                    "solution": "s = 'racecar'\nprint(s == s[::-1])",
                }
            ],
            assessment_items=[
                {
                    "id": "ch05-t01-q1",
                    "type": "output",
                    "prompt": "What does `'abcdef'[1:5:2]` return?",
                    "options": ["'bd'", "'bdf'", "'bce'", "'be'"],
                    "answer_index": 0,
                    "explanation": "Indices 1 and 3 (`'b'`, `'d'`); index 5 is excluded.",
                }
            ],
        ),
        _unit(
            title="5.2 Immutability",
            summary="Understand why `word[0] = 'b'` raises `TypeError` and how string methods always return new strings.",
            why_it_exists="Immutability lets Python safely share strings, hash them as dictionary keys, and prevent accidental mutation bugs.",
            concept_paragraphs=[
                "Strings cannot be modified in place. Operations like `replace()` or `upper()` return a **brand-new string** — forgetting to reassign the result is a classic beginner bug.",
            ],
            analogy="A printed book page can't be rewritten with your pen directly in memory; you print a revised page and rebind your label to the new page.",
            syntax_variations=[
                {"label": "Rebuilding instead of mutating", "code": "word = 'cat'\n# word[0] = 'b'  # TypeError\nword = 'b' + word[1:]  # 'bat'"},
            ],
            demos=[
                {
                    "title": "Creating a new string",
                    "code": "word = \"cat\"\nword = \"b\" + word[1:]\nprint(word)",
                    "expected_output": "bat",
                    "line_by_line": [{"line": "word = 'b' + word[1:]", "explanation": "Builds `'bat'` and rebinds `word` to it."}],
                }
            ],
            common_mistakes=[
                {
                    "title": "Ignoring return value of string methods",
                    "wrong": "s = 'hello'\ns.upper()\nprint(s)  # Still 'hello'!",
                    "right": "s = 'hello'\ns = s.upper()\nprint(s)  # 'HELLO'",
                    "explanation": "Because strings are immutable, `.upper()` returns a new string rather than modifying `s`.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch05-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Change `'cold'` to `'bold'` using slicing and concatenation.",
                    "starter_code": "w = 'cold'\n",
                    "hints": ["`'b' + w[1:]`."],
                    "solution": "w = 'cold'\nw = 'b' + w[1:]\nprint(w)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch05-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Replace `'a'` with `'o'` in `s = 'banana'` and print the updated string.",
                    "starter_code": "s = 'banana'\n",
                    "test_hint": "Assign the return value of `s.replace('a', 'o')`.",
                    "solution": "s = 'banana'\ns = s.replace('a', 'o')\nprint(s)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch05-t02-q1",
                    "type": "output",
                    "prompt": "What prints?\n```python\ns = 'abc'\ns.upper()\nprint(s)\n```",
                    "options": ["ABC", "abc", "TypeError", "None"],
                    "answer_index": 1,
                    "explanation": "`s.upper()` creates a new string; without reassigning `s`, `s` remains `'abc'`.",
                }
            ],
        ),
        _unit(
            title="5.3 Common string methods",
            summary="Use Python's complete everyday string toolkit: casefold, strip, split, join, replace, find vs index, count, startswith/endswith, and character checks.",
            why_it_exists="Text parsing, cleaning, normalization, and interview string problems become trivial when you know the built-in methods.",
            concept_paragraphs=[
                "Learn the subtle differences: `find()` returns `-1` when a substring is missing; `index()` raises `ValueError`. `casefold()` performs stronger Unicode case normalization than `lower()` (e.g. `'Straße'.casefold() == 'strasse'`).",
            ],
            analogy="String methods are a Swiss-army knife for text processing — each blade handles one clean job.",
            syntax_variations=[
                {"label": "Cleaning pipeline", "code": "raw = '  red,green,blue  '\nparts = raw.strip().split(',')\nprint(' | '.join(parts))"},
            ],
            tables=[
                {
                    "title": "Common String Methods (Handbook Table)",
                    "headers": ["Method", "Purpose", "Example"],
                    "rows": [
                        ["lower(), upper(), title()", "Change letter case.", '"Hello".lower() -> "hello"'],
                        ["casefold()", "Strong case normalisation for comparisons.", '"Straße".casefold()'],
                        ["strip(), lstrip(), rstrip()", "Remove whitespace or specified edge characters.", '"  hi  ".strip()'],
                        ["split(sep)", "Split text into a list.", '"a,b,c".split(",")'],
                        ["join(iterable)", "Join strings using a separator.", '"-".join(["a", "b"])'],
                        ["replace(old, new)", "Replace occurrences.", '"banana".replace("a", "o")'],
                        ["find(sub)", "Return first position or -1.", '"banana".find("na")'],
                        ["index(sub)", "Like find(), but raises ValueError if missing.", '"banana".index("na")'],
                        ["count(sub)", "Count non-overlapping occurrences.", '"banana".count("a")'],
                        ["startswith(), endswith()", "Check prefixes or suffixes.", '"notes.txt".endswith(".txt")'],
                        ["isdigit(), isalpha(), isalnum()", "Character-category checks.", '"123".isdigit()'],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Trimming, splitting, joining, and suffix check",
                    "code": "raw = \"  red,green,blue  \"\nparts = raw.strip().split(\",\")\nprint(parts)\nprint(\" | \".join(parts))\nfilename = \"report.pdf\"\nprint(filename.endswith(\".pdf\"))",
                    "expected_output": "['red', 'green', 'blue']\nred | green | blue\nTrue",
                    "line_by_line": [{"line": "raw.strip().split(',')", "explanation": "First strips edge whitespace, then splits on commas into a list."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch05-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Given `s = '  Python Is Fun  '`, strip whitespace, lowercase it, split on spaces, and rejoin with `'-'`.",
                    "starter_code": "s = '  Python Is Fun  '\n",
                    "hints": ["Chain `.strip().lower().split()`, then `'-'.join(...)`."],
                    "solution": "s = '  Python Is Fun  '\nprint('-'.join(s.strip().lower().split()))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch05-t03-i1",
                    "difficulty": "medium",
                    "prompt": "Keep only alphanumeric characters from `raw = 'A man, a plan: 2026!'` and lowercase them.",
                    "starter_code": "raw = 'A man, a plan: 2026!'\n",
                    "test_hint": "Use `''.join(ch.lower() for ch in raw if ch.isalnum())`.",
                    "solution": "raw = 'A man, a plan: 2026!'\nprint(''.join(ch.lower() for ch in raw if ch.isalnum()))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch05-t03-q1",
                    "type": "concept",
                    "prompt": "How does `str.find()` differ from `str.index()` when the substring is absent?",
                    "options": [
                        "`find()` raises `KeyError`; `index()` returns `-1`.",
                        "`find()` returns `-1`; `index()` raises `ValueError`.",
                        "Both return `None`.",
                        "There is no difference.",
                    ],
                    "answer_index": 1,
                    "explanation": "`find()` returns `-1` safely; `index()` raises `ValueError`.",
                }
            ],
        ),
        _unit(
            title="5.4 ord(), chr() and Unicode",
            summary="Translate between characters and Unicode code points with `ord()` and `chr()`.",
            why_it_exists="Essential for frequency arrays (`ord(ch) - ord('a')`), Caesar ciphers, and handling international text beyond ASCII.",
            concept_paragraphs=[
                "`ord(character)` returns the Unicode code point integer of a single character. `chr(number)` converts a valid code point back into a character.",
                "ASCII (0–127) is just a tiny subset of Unicode — Python strings handle symbols like `₹` seamlessly.",
            ],
            analogy="`ord` looks up a letter's catalog number in the global Unicode dictionary; `chr` looks up the letter from its number.",
            syntax_variations=[
                {"label": "Code point mapping", "code": "ord('A')          # 65\nchr(65)           # 'A'\nord(ch) - ord('a')  # 0..25 index for lowercase letter"},
            ],
            demos=[
                {
                    "title": "ASCII & Unicode code points",
                    "code": "print(ord(\"A\"))\nprint(chr(65))\nprint(ord(\"₹\"))",
                    "expected_output": "65\nA\n8377",
                    "line_by_line": [{"line": "ord('₹')", "explanation": "Returns the Unicode code point for the Indian rupee symbol."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch05-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Compute the 0-based alphabet index of `'g'` using `ord()`.",
                    "starter_code": "ch = 'g'\n",
                    "hints": ["Subtract `ord('a')` from `ord(ch)`."],
                    "solution": "ch = 'g'\nprint(ord(ch) - ord('a'))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch05-t04-i1",
                    "difficulty": "medium",
                    "prompt": "Shift lowercase `'a'` through `'z'` by +1 wrapping `'z'` back to `'a'` for `'abcxyz'`.",
                    "starter_code": "s = 'abcxyz'\n",
                    "test_hint": "`chr((ord(c) - ord('a') + 1) % 26 + ord('a'))`.",
                    "solution": "s = 'abcxyz'\nprint(''.join(chr((ord(c) - ord('a') + 1) % 26 + ord('a')) for c in s))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch05-t04-q1",
                    "type": "output",
                    "prompt": "What does `ord('c') - ord('a')` evaluate to?",
                    "options": ["1", "2", "3", "99"],
                    "answer_index": 1,
                    "explanation": "'a'=97, 'c'=99, so 99 - 97 = 2.",
                }
            ],
        ),
        _unit(
            title="5.5 Efficient string building",
            summary="Collect string pieces in a list and call `''.join(parts)` once to avoid quadratic intermediate copying in loops.",
            why_it_exists="Because strings are immutable, repeated `res += chunk` in a large loop creates many intermediate strings. Collecting in a list and joining once is the standard Pythonic idiom.",
            concept_paragraphs=[
                "Append fragments to a `list`, then assemble the final string once with `sep.join(words)`.",
            ],
            analogy="Instead of taping a new sheet of paper onto a growing scroll after every word, write all words onto cards and bind them together once at the end.",
            syntax_variations=[
                {"label": "Join Pattern", "code": "words = ['Python', 'is', 'readable']\nmessage = ' '.join(words)"},
            ],
            demos=[
                {
                    "title": "List + join pattern",
                    "code": "words = [\"Python\", \"is\", \"readable\"]\nmessage = \" \".join(words)\nprint(message)",
                    "expected_output": "Python is readable",
                    "line_by_line": [{"line": "' '.join(words)", "explanation": "Allocates one final string containing all elements separated by `' '`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch05-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Build `'0-1-2-3-4'` using `'-'.join(...)` and a comprehension over `range(5)`.",
                    "starter_code": "# remember join expects strings!\n",
                    "hints": ["Convert each int with `str(i)`."],
                    "solution": "print('-'.join(str(i) for i in range(5)))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch05-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Rewrite a loop using `+=` into a list-collect + `''.join()` pattern.",
                    "starter_code": "parts = []\nfor ch in ['P', 'y', 't', 'h', 'o', 'n']:\n    parts.append(ch)\n",
                    "test_hint": "Finish with `print(''.join(parts))`.",
                    "solution": "parts = []\nfor ch in ['P', 'y', 't', 'h', 'o', 'n']:\n    parts.append(ch)\nprint(''.join(parts))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch05-t05-q1",
                    "type": "concept",
                    "prompt": "Why is collecting chunks in a list and calling `''.join()` preferred inside large loops?",
                    "options": [
                        "Strings are immutable, so repeated concatenation creates many intermediate strings.",
                        "`join()` works on integers without converting them.",
                        "`+` does not work on strings.",
                        "Lists automatically sort strings.",
                    ],
                    "answer_index": 0,
                    "explanation": "Collecting into a list and joining once avoids excessive intermediate string allocations.",
                }
            ],
        ),
    ],
}
