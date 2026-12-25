"""Canonical Python Handbook Lessons — Part 3: Chapters 9 to 12."""

from __future__ import annotations

from app.content.python.part1_foundations import _unit

CHAPTERS_9_TO_12: dict[str, list[dict]] = {
    "py-ch09-oop": [
        _unit(
            title="9.1 Classes, objects and self",
            summary="Model data and behaviour together using blueprints (`class`), concrete instances, and explicit `self`.",
            why_it_exists="OOP keeps related state and the rules that operate on it in one cohesive place — vital for clean LLD and Python data structures.",
            concept_paragraphs=[
                "Think of a class as a blueprint and an object as one concrete instance created from it.",
                "`self` refers to the current instance and is written explicitly as the first parameter of ordinary instance methods. Calling `student1.display()` automatically passes `student1` as `self`.",
            ],
            analogy="A class is an architectural house plan; each object built from it is a separate house with its own paint color and address (`self`).",
            syntax_variations=[
                {"label": "Class & Instance", "code": "class Student:\n    def __init__(self, name, marks):\n        self.name = name\n        self.marks = marks\n    def display(self):\n        print(f'{self.name}: {self.marks}')"},
            ],
            demos=[
                {
                    "title": "Two independent Student instances",
                    "code": "class Student:\n    def __init__(self, name, marks):\n        self.name = name\n        self.marks = marks\n    def display(self):\n        print(f\"{self.name}: {self.marks}\")\n\nstudent1 = Student(\"Asha\", 92)\nstudent2 = Student(\"Bala\", 85)\nstudent1.display()\nstudent2.display()",
                    "expected_output": "Asha: 92\nBala: 85",
                    "line_by_line": [{"line": "self.name = name", "explanation": "Stores `name` on THIS specific instance, not on the class."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Define class `Counter` with `self.value = 0` and method `inc(self)` that adds 1.",
                    "starter_code": "class Counter:\n    pass\n",
                    "hints": ["Add `__init__(self)` and `inc(self)`."],
                    "solution": "class Counter:\n    def __init__(self):\n        self.value = 0\n    def inc(self):\n        self.value += 1\nc = Counter()\nc.inc()\nprint(c.value)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Create a `Point(x, y)` class with a `move(dx, dy)` method.",
                    "starter_code": "class Point:\n    pass\n",
                    "test_hint": "Update `self.x += dx` and `self.y += dy`.",
                    "solution": "class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def move(self, dx, dy):\n        self.x += dx\n        self.y += dy\np = Point(1, 2)\np.move(3, -1)\nprint(p.x, p.y)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t01-q1",
                    "type": "concept",
                    "prompt": "What does `self` refer to inside an ordinary instance method?",
                    "options": ["The class itself", "The current instance on which the method was called", "The parent class", "Global scope"],
                    "answer_index": 1,
                    "explanation": "`self` binds to the specific object instance invoking the method.",
                }
            ],
        ),
        _unit(
            title="9.2 Constructor and instance attributes",
            summary="Initialize per-object state cleanly inside `__init__` and mutate it via instance methods.",
            why_it_exists="Ensures every newly constructed object starts in a valid, predictable state.",
            concept_paragraphs=[
                "`__init__` is the initializer called immediately after Python creates a new instance. Instance attributes belong to one object and are assigned through `self.attribute_name`.",
            ],
            analogy="The unboxing setup step that assigns serial number and initial settings to one specific laptop.",
            syntax_variations=[
                {"label": "Laptop Initializer", "code": "class Laptop:\n    def __init__(self, brand, ram_gb):\n        self.brand = brand\n        self.ram_gb = ram_gb\n    def upgrade_ram(self, extra_gb):\n        self.ram_gb += extra_gb"},
            ],
            demos=[
                {
                    "title": "Upgrading instance state",
                    "code": "class Laptop:\n    def __init__(self, brand, ram_gb):\n        self.brand = brand\n        self.ram_gb = ram_gb\n    def upgrade_ram(self, extra_gb):\n        self.ram_gb += extra_gb\n\nmachine = Laptop(\"Lenovo\", 16)\nmachine.upgrade_ram(8)\nprint(machine.ram_gb)",
                    "expected_output": "24",
                    "line_by_line": [{"line": "machine.upgrade_ram(8)", "explanation": "Mutates `machine.ram_gb` from 16 to 24."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Add a `downgrade_ram` check or `describe()` method returning `'<brand> (<ram_gb>GB)'`.",
                    "starter_code": "class Laptop:\n    def __init__(self, brand, ram_gb):\n        self.brand = brand\n        self.ram_gb = ram_gb\n",
                    "hints": ["Return `f'{self.brand} ({self.ram_gb}GB)'`."],
                    "solution": "class Laptop:\n    def __init__(self, brand, ram_gb):\n        self.brand = brand\n        self.ram_gb = ram_gb\n    def describe(self):\n        return f'{self.brand} ({self.ram_gb}GB)'\nprint(Laptop('Lenovo', 16).describe())",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Create `Rectangle(w, h)` with `area()` and `perimeter()` methods.",
                    "starter_code": "class Rectangle:\n    pass\n",
                    "test_hint": "`w * h` and `2 * (w + h)`.",
                    "solution": "class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return self.w * self.h\n    def perimeter(self):\n        return 2 * (self.w + self.h)\nr = Rectangle(4, 5)\nprint(r.area(), r.perimeter())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t02-q1",
                    "type": "concept",
                    "prompt": "Where should per-object mutable attributes like `self.items = []` be initialized?",
                    "options": ["As class attributes", "Inside `__init__` on `self`", "As global variables", "Inside `__repr__`"],
                    "answer_index": 1,
                    "explanation": "Initializing inside `__init__` ensures every instance owns its own separate list.",
                }
            ],
        ),
        _unit(
            title="9.3 Class attributes",
            summary="Share immutable constants across instances on the class — never share mutable per-object state as a class attribute.",
            why_it_exists="Saves memory and expresses truly shared metadata like `school` or `tax_rate`.",
            concept_paragraphs=[
                "A class attribute lives on the class object and is visible through instances unless shadowed by an instance attribute of the same name.",
                "Never put `items = []` on the class when each instance expects its own list — mutating it via one instance mutates it for ALL instances!",
            ],
            analogy="The university name printed on every student ID card (shared) vs each student's individual name (instance).",
            syntax_variations=[
                {"label": "Shared Constant", "code": "class Student:\n    school = 'Example University'\n    def __init__(self, name):\n        self.name = name"},
            ],
            demos=[
                {
                    "title": "Shared class attribute",
                    "code": "class Student:\n    school = \"Example University\"\n    def __init__(self, name):\n        self.name = name\n\none = Student(\"Asha\")\ntwo = Student(\"Bala\")\nprint(one.school, two.school)",
                    "expected_output": "Example University Example University",
                    "line_by_line": [{"line": "school = 'Example University'", "explanation": "Stored once on `Student`, looked up through both instances."}],
                }
            ],
            common_mistakes=[
                {
                    "title": "Mutable class attribute shared unintentionally",
                    "wrong": "class Cart:\n    items = []  # Shared by EVERY Cart!",
                    "right": "class Cart:\n    def __init__(self):\n        self.items = []  # Fresh per Cart",
                    "explanation": "A class-level list is shared across every instance.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Track total created instances using a class attribute `User.count` incremented inside `__init__`.",
                    "starter_code": "class User:\n    count = 0\n    def __init__(self, name):\n        pass\n",
                    "hints": ["Increment `User.count += 1` inside `__init__`."],
                    "solution": "class User:\n    count = 0\n    def __init__(self, name):\n        self.name = name\n        User.count += 1\nUser('A')\nUser('B')\nprint(User.count)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Demonstrate shadowing `s1.school = 'Other'` without altering `s2.school` or `Student.school`.",
                    "starter_code": "class Student:\n    school = 'Uni'\n",
                    "test_hint": "Assigning on the instance creates an instance attribute that shadows the class attribute.",
                    "solution": "class Student:\n    school = 'Uni'\ns1, s2 = Student(), Student()\ns1.school = 'Other'\nprint(s1.school, s2.school, Student.school)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t03-q1",
                    "type": "output",
                    "prompt": "What prints?\n```python\nclass Bag:\n    items = []\na, b = Bag(), Bag()\na.items.append(1)\nprint(b.items)\n```",
                    "options": ["[]", "[1]", "AttributeError", "None"],
                    "answer_index": 1,
                    "explanation": "`items` is a mutable class attribute shared by both `a` and `b`.",
                }
            ],
        ),
        _unit(
            title="9.4 Instance, class and static methods",
            summary="Choose cleanly between instance methods (`self`), `@classmethod` (`cls`, e.g. alternative constructors), and `@staticmethod` (utilities).",
            why_it_exists="Communicates intent directly in the method signature: does this operation touch an instance, the class, or neither?",
            concept_paragraphs=[
                "Instance methods receive `self`; `@classmethod` receives `cls` (great for factory constructors like `Temperature.from_fahrenheit(77)`); `@staticmethod` receives no implicit first argument.",
            ],
            analogy="An instance method tunes one car; a class method builds a new car from an alternate spec; a static method checks whether a tire pressure number is valid.",
            syntax_variations=[
                {"label": "Three Method Types", "code": "def as_fahrenheit(self): ...\n@classmethod\ndef from_fahrenheit(cls, value): return cls((value - 32) * 5 / 9)\n@staticmethod\ndef is_valid(value): return isinstance(value, (int, float))"},
            ],
            tables=[
                {
                    "title": "Method Types (Handbook Table)",
                    "headers": ["Method type", "First parameter", "Typical purpose"],
                    "rows": [
                        ["Instance method", "self", "Reads or changes one object."],
                        ["Class method", "cls", "Works with class-level state or provides an alternative constructor."],
                        ["Static method", "None automatically", "A related utility that does not need instance or class state."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Temperature class with all 3 method types",
                    "code": "class Temperature:\n    unit = \"C\"\n    def __init__(self, value):\n        self.value = value\n    def as_fahrenheit(self):\n        return self.value * 9 / 5 + 32\n    @classmethod\n    def from_fahrenheit(cls, value):\n        return cls((value - 32) * 5 / 9)\n    @staticmethod\n    def is_valid(value):\n        return isinstance(value, (int, float))\n\nroom = Temperature.from_fahrenheit(77)\nprint(room.value, room.as_fahrenheit(), Temperature.is_valid(25))",
                    "expected_output": "25.0 77.0 True",
                    "line_by_line": [{"line": "return cls(...)", "explanation": "Using `cls` instead of hardcoded `Temperature` supports subclasses properly."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t04-g1",
                    "difficulty": "medium",
                    "prompt": "Add `@classmethod from_string(cls, text)` to `Point(x, y)` parsing `'3,4'`.",
                    "starter_code": "class Point:\n    def __init__(self, x, y):\n        self.x, self.y = x, y\n",
                    "hints": ["Split on `','` and call `cls(int(x), int(y))`."],
                    "solution": "class Point:\n    def __init__(self, x, y):\n        self.x, self.y = x, y\n    @classmethod\n    def from_string(cls, text):\n        x, y = map(int, text.split(','))\n        return cls(x, y)\np = Point.from_string('3,4')\nprint(p.x, p.y)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Add `@staticmethod is_positive(amount)` to a `Wallet` helper class.",
                    "starter_code": "class Wallet:\n    pass\n",
                    "test_hint": "Return `amount > 0` without `self` or `cls`.",
                    "solution": "class Wallet:\n    @staticmethod\n    def is_positive(amount):\n        return amount > 0\nprint(Wallet.is_positive(10), Wallet.is_positive(-3))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t04-q1",
                    "type": "concept",
                    "prompt": "Which decorator is best for an alternative constructor like `Date.from_iso('2026-01-01')`?",
                    "options": ["@staticmethod", "@classmethod", "@property", "@abstractmethod"],
                    "answer_index": 1,
                    "explanation": "`@classmethod` receives `cls` so it constructs and returns an instance of the class (or subclass).",
                }
            ],
        ),
        _unit(
            title="9.5 Encapsulation and naming conventions",
            summary="Bundle state with validating methods using Python's `_internal` convention and understand `__name` mangling.",
            why_it_exists="Prevents callers from silently putting objects into invalid states (like negative bank balances).",
            concept_paragraphs=[
                "Python relies on conventions rather than strict `private` keywords: `_balance` signals 'internal use'. Double leading underscore `__balance` triggers **name mangling** (`_ClassName__balance`) to avoid subclass collisions — it is NOT true security or absolute privacy.",
            ],
            analogy="A teller counter: customers ask `deposit(50)` instead of reaching behind the glass to edit the ledger directly.",
            syntax_variations=[
                {"label": "Encapsulated Balance", "code": "class BankAccount:\n    def __init__(self, opening_balance=0):\n        self._balance = opening_balance\n    def deposit(self, amount):\n        if amount <= 0: raise ValueError('Deposit must be positive')\n        self._balance += amount"},
            ],
            demos=[
                {
                    "title": "Validating deposits on BankAccount",
                    "code": "class BankAccount:\n    def __init__(self, opening_balance=0):\n        self._balance = opening_balance\n    def deposit(self, amount):\n        if amount <= 0:\n            raise ValueError(\"Deposit must be positive\")\n        self._balance += amount\n    def get_balance(self):\n        return self._balance\n\nacc = BankAccount(100)\nacc.deposit(50)\nprint(acc.get_balance())",
                    "expected_output": "150",
                    "line_by_line": [{"line": "self._balance", "explanation": "Single underscore signals internal state managed via methods."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Add a `withdraw(amount)` method validating `amount > 0` and `amount <= self._balance`.",
                    "starter_code": "class BankAccount:\n    def __init__(self, bal=0):\n        self._balance = bal\n",
                    "hints": ["Raise `ValueError` for invalid or insufficient amount."],
                    "solution": "class BankAccount:\n    def __init__(self, bal=0):\n        self._balance = bal\n    def withdraw(self, amount):\n        if amount <= 0 or amount > self._balance:\n            raise ValueError('Invalid withdrawal')\n        self._balance -= amount\nacc = BankAccount(100)\nacc.withdraw(40)\nprint(acc._balance)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Explain in a comment the difference between `_x` and `__x` inside a class.",
                    "starter_code": "# _x = convention; __x = name mangling\n",
                    "test_hint": "`__x` becomes `_ClassName__x`.",
                    "solution": "class Demo:\n    def __init__(self):\n        self._internal = 1\n        self.__mangled = 2\nd = Demo()\nprint(d._internal, d._Demo__mangled)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t05-q1",
                    "type": "concept",
                    "prompt": "What does a double leading underscore (`self.__secret`) do in Python?",
                    "options": [
                        "Encrypts the attribute in memory.",
                        "Performs name mangling (`_ClassName__secret`), not true security.",
                        "Makes the attribute read-only.",
                        "Shares it across all classes.",
                    ],
                    "answer_index": 1,
                    "explanation": "Double underscore triggers name mangling to reduce accidental name clashes in subclasses.",
                }
            ],
        ),
        _unit(
            title="9.6 Properties (@property)",
            summary="Expose validated getter/setter logic behind clean attribute syntax using `@property`.",
            why_it_exists="Lets callers write clean `item.price = 120` while you enforce invariants (`value < 0` raises `ValueError`).",
            concept_paragraphs=[
                "With `@property`, even `self.price = price` inside `__init__` runs through the setter validator automatically!",
            ],
            analogy="A smart thermostat dial: looks like reading/setting a plain number, while internally preventing impossible temperatures.",
            syntax_variations=[
                {"label": "Getter + Setter", "code": "@property\ndef price(self): return self._price\n@price.setter\ndef price(self, value):\n    if value < 0: raise ValueError('Negative')\n    self._price = value"},
            ],
            demos=[
                {
                    "title": "Validated Product.price",
                    "code": "class Product:\n    def __init__(self, price):\n        self.price = price\n    @property\n    def price(self):\n        return self._price\n    @price.setter\n    def price(self, value):\n        if value < 0:\n            raise ValueError(\"Price cannot be negative\")\n        self._price = value\n\nitem = Product(99)\nitem.price = 120\nprint(item.price)",
                    "expected_output": "120",
                    "line_by_line": [{"line": "self.price = price", "explanation": "Triggers `@price.setter` even during initialization."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t06-g1",
                    "difficulty": "medium",
                    "prompt": "Add a read-only `@property area` to `Square(side)` returning `self.side ** 2`.",
                    "starter_code": "class Square:\n    def __init__(self, side):\n        self.side = side\n",
                    "hints": ["Define `@property def area(self): return self.side ** 2`."],
                    "solution": "class Square:\n    def __init__(self, side):\n        self.side = side\n    @property\n    def area(self):\n        return self.side ** 2\nprint(Square(5).area)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t06-i1",
                    "difficulty": "medium",
                    "prompt": "Add a setter for `Percent(value)` enforcing `0 <= value <= 100`.",
                    "starter_code": "class Percent:\n    pass\n",
                    "test_hint": "Raise `ValueError` outside `[0, 100]`.",
                    "solution": "class Percent:\n    def __init__(self, value):\n        self.value = value\n    @property\n    def value(self):\n        return self._value\n    @value.setter\n    def value(self, v):\n        if not (0 <= v <= 100):\n            raise ValueError('Must be 0..100')\n        self._value = v\nprint(Percent(75).value)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t06-q1",
                    "type": "concept",
                    "prompt": "What happens if you define `@property` without a matching `.setter`?",
                    "options": ["It becomes read-only (assignment raises `AttributeError`).", "It accepts any value silently.", "It deletes the attribute.", "SyntaxError."],
                    "answer_index": 0,
                    "explanation": "A property without a setter is read-only.",
                }
            ],
        ),
        _unit(
            title="9.7 Inheritance and method overriding",
            summary="Reuse parent behaviour, specialize methods via overriding, and delegate cleanly with `super()`.",
            why_it_exists="Models genuine 'is-a' hierarchies without duplicating shared code.",
            concept_paragraphs=[
                "A child class inherits attributes and methods from its parent class and can override any method with a specialized implementation. Use `super()` to call the parent's implementation cleanly.",
            ],
            analogy="Every `Dog` *is an* `Animal` — it inherits having a `name`, while overriding `speak()` to bark.",
            syntax_variations=[
                {"label": "Override & super()", "code": "class Dog(Animal):\n    def speak(self): return 'Woof!'"},
            ],
            demos=[
                {
                    "title": "Animal subclasses",
                    "code": "class Animal:\n    def __init__(self, name):\n        self.name = name\n    def speak(self):\n        return \"Some sound\"\n\nclass Dog(Animal):\n    def speak(self):\n        return \"Woof!\"\n\nclass Cat(Animal):\n    def speak(self):\n        return \"Meow!\"\n\nfor pet in [Dog(\"Rocky\"), Cat(\"Milo\")]:\n    print(pet.name, pet.speak())",
                    "expected_output": "Rocky Woof!\nMilo Meow!",
                    "line_by_line": [{"line": "pet.speak()", "explanation": "Dispatches dynamically to `Dog.speak` or `Cat.speak`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t07-g1",
                    "difficulty": "easy",
                    "prompt": "Add `Manager(Employee)` calling `super().__init__(name, salary)` and adding `self.team_size`.",
                    "starter_code": "class Employee:\n    def __init__(self, name, salary):\n        self.name, self.salary = name, salary\n",
                    "hints": ["Call `super().__init__(name, salary)` first."],
                    "solution": "class Employee:\n    def __init__(self, name, salary):\n        self.name, self.salary = name, salary\nclass Manager(Employee):\n    def __init__(self, name, salary, team_size):\n        super().__init__(name, salary)\n        self.team_size = team_size\nm = Manager('Asha', 100, 5)\nprint(m.name, m.team_size)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t07-i1",
                    "difficulty": "easy",
                    "prompt": "Override `speak()` in `Bird(Animal)` returning `'Tweet!'`.",
                    "starter_code": "class Animal:\n    def speak(self): return '...'\n",
                    "test_hint": "Define `class Bird(Animal):`.",
                    "solution": "class Animal:\n    def speak(self): return '...'\nclass Bird(Animal):\n    def speak(self): return 'Tweet!'\nprint(Bird().speak())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t07-q1",
                    "type": "concept",
                    "prompt": "What is the role of `super()` inside a subclass method?",
                    "options": ["Creates a global variable.", "Delegates to the parent/next class in the method resolution order.", "Deletes the parent class.", "Makes a method private."],
                    "answer_index": 1,
                    "explanation": "`super()` invokes the inherited method implementation without hardcoding the parent class name.",
                }
            ],
        ),
        _unit(
            title="9.8 Polymorphism and duck typing",
            summary="Write flexible functions that rely on behaviour (`report.export()`) rather than rigid class checks.",
            why_it_exists="Duck typing lets unrelated classes plug into the same workflow seamlessly.",
            concept_paragraphs=[
                "Polymorphism means different objects respond to the same operation in their own way. In Python, duck typing means: 'if it supports `.export()`, `save_report()` accepts it regardless of its inheritance chain.'",
            ],
            analogy="A universal power plug works with any device that fits the socket — laptop, lamp, or charger.",
            syntax_variations=[
                {"label": "Duck-Typed Interface", "code": "def save_report(report):\n    print(report.export())"},
            ],
            demos=[
                {
                    "title": "PDFReport & CSVReport sharing export()",
                    "code": "class PDFReport:\n    def export(self):\n        return \"PDF bytes\"\nclass CSVReport:\n    def export(self):\n        return \"CSV text\"\n\ndef save_report(report):\n    print(report.export())\n\nsave_report(PDFReport())\nsave_report(CSVReport())",
                    "expected_output": "PDF bytes\nCSV text",
                    "line_by_line": [{"line": "save_report(report)", "explanation": "Requires only `.export()`, not a shared base class."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t08-g1",
                    "difficulty": "easy",
                    "prompt": "Add a `JSONReport` class with `.export()` returning `'{\"ok\": true}'` and pass it to `save_report()`.",
                    "starter_code": "def save_report(r): print(r.export())\n",
                    "hints": ["Implement `export(self)`."],
                    "solution": "def save_report(r): print(r.export())\nclass JSONReport:\n    def export(self): return '{\"ok\": true}'\nsave_report(JSONReport())",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t08-i1",
                    "difficulty": "easy",
                    "prompt": "Write `total_area(shapes)` summing `.area()` across heterogeneous `Square` and `Circle` objects.",
                    "starter_code": "# duck typing over .area()\n",
                    "test_hint": "`sum(s.area() for s in shapes)`.",
                    "solution": "class Sq:\n    def __init__(self, s): self.s = s\n    def area(self): return self.s * self.s\nclass Rect:\n    def __init__(self, w, h): self.w, self.h = w, h\n    def area(self): return self.w * self.h\ndef total_area(shapes): return sum(s.area() for s in shapes)\nprint(total_area([Sq(3), Rect(2, 5)]))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t08-q1",
                    "type": "concept",
                    "prompt": "What characterizes duck typing in Python?",
                    "options": [
                        "Checking `type(obj) == ExactClass` everywhere.",
                        "Caring whether an object supports the required methods/behaviour rather than its exact class.",
                        "Using only static methods.",
                        "Disabling inheritance.",
                    ],
                    "answer_index": 1,
                    "explanation": "Duck typing checks capabilities (behaviour) rather than rigid nominal type hierarchies.",
                }
            ],
        ),
        _unit(
            title="9.9 Abstraction (ABC, @abstractmethod)",
            summary="Define formal contracts using `abc.ABC` and `@abstractmethod` so incomplete subclasses cannot be instantiated.",
            why_it_exists="Great for plugin architectures and LLD designs where every concrete implementation must supply required methods.",
            concept_paragraphs=[
                "Inherit from `ABC` and decorate required methods with `@abstractmethod`. Instantiating a subclass that forgets to implement an abstract method raises `TypeError` immediately.",
            ],
            analogy="A checklist contract that a builder must sign off completely before opening the doors.",
            syntax_variations=[
                {"label": "Abstract Base Class", "code": "from abc import ABC, abstractmethod\nclass Shape(ABC):\n    @abstractmethod\n    def area(self): pass"},
            ],
            demos=[
                {
                    "title": "Shape ABC and Rectangle",
                    "code": "from abc import ABC, abstractmethod\n\nclass Shape(ABC):\n    @abstractmethod\n    def area(self):\n        pass\n\nclass Rectangle(Shape):\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n    def area(self):\n        return self.width * self.height\n\nprint(Rectangle(4, 5).area())",
                    "expected_output": "20",
                    "line_by_line": [{"line": "Rectangle(4, 5)", "explanation": "Allowed because `area()` is implemented; instantiating `Shape()` raises `TypeError`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t09-g1",
                    "difficulty": "medium",
                    "prompt": "Define `Notifier(ABC)` with abstract `send(msg)` and concrete `EmailNotifier`.",
                    "starter_code": "from abc import ABC, abstractmethod\n",
                    "hints": ["Implement `send(self, msg)` inside `EmailNotifier(Notifier)`."],
                    "solution": "from abc import ABC, abstractmethod\nclass Notifier(ABC):\n    @abstractmethod\n    def send(self, msg): pass\nclass EmailNotifier(Notifier):\n    def send(self, msg): return f'Email: {msg}'\nprint(EmailNotifier().send('Hi'))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t09-i1",
                    "difficulty": "easy",
                    "prompt": "Catch the `TypeError` when trying to instantiate `Shape()` directly.",
                    "starter_code": "from abc import ABC, abstractmethod\nclass Shape(ABC):\n    @abstractmethod\n    def area(self): pass\n",
                    "test_hint": "Use `try: Shape() except TypeError as e: print(e)`.",
                    "solution": "from abc import ABC, abstractmethod\nclass Shape(ABC):\n    @abstractmethod\n    def area(self): pass\ntry:\n    Shape()\nexcept TypeError:\n    print('Cannot instantiate abstract class')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t09-q1",
                    "type": "output",
                    "prompt": "What happens when you try to instantiate an `ABC` subclass that forgot to implement an `@abstractmethod`?",
                    "options": ["Returns `None`", "Raises `TypeError`", "Raises `NotImplementedError` on import", "Works silently"],
                    "answer_index": 1,
                    "explanation": "Python blocks instantiation with `TypeError` until all abstract methods are implemented.",
                }
            ],
        ),
        _unit(
            title="9.10 Composition",
            summary="Assemble complex objects from smaller helper objects ('has-a') instead of brittle deep inheritance trees.",
            why_it_exists="Composition keeps components swappable, testable, and decoupled — a core LLD best practice.",
            concept_paragraphs=[
                "A `Phone` *has a* `Battery`. Delegating `phone.charge()` to `self.battery.charge()` lets you swap battery implementations without rewriting inheritance.",
            ],
            analogy="Building with LEGO bricks rather than carving everything from one rigid block of marble.",
            syntax_variations=[
                {"label": "Has-a delegation", "code": "class Phone:\n    def __init__(self):\n        self.battery = Battery()\n    def charge(self):\n        return self.battery.charge()"},
            ],
            demos=[
                {
                    "title": "Phone composed with Battery",
                    "code": "class Battery:\n    def charge(self):\n        return \"Battery charged\"\nclass Phone:\n    def __init__(self):\n        self.battery = Battery()\n    def charge(self):\n        return self.battery.charge()\n\nprint(Phone().charge())",
                    "expected_output": "Battery charged",
                    "line_by_line": [{"line": "self.battery = Battery()", "explanation": "Stores a component object as an attribute."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t10-g1",
                    "difficulty": "easy",
                    "prompt": "Pass `battery` into `Phone.__init__(self, battery)` (dependency injection) so callers can swap batteries.",
                    "starter_code": "class Battery:\n    def charge(self): return 'Standard charged'\n",
                    "hints": ["Store `self.battery = battery`."],
                    "solution": "class Battery:\n    def charge(self): return 'Standard charged'\nclass Phone:\n    def __init__(self, battery): self.battery = battery\n    def charge(self): return self.battery.charge()\nprint(Phone(Battery()).charge())",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t10-i1",
                    "difficulty": "easy",
                    "prompt": "Build `Car` composing an `Engine` with `.start()` returning `'Vroom'`.",
                    "starter_code": "# has-a relationship\n",
                    "test_hint": "`self.engine.start()`.",
                    "solution": "class Engine:\n    def start(self): return 'Vroom'\nclass Car:\n    def __init__(self): self.engine = Engine()\n    def start(self): return self.engine.start()\nprint(Car().start())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t10-q1",
                    "type": "concept",
                    "prompt": "What relationship does composition model?",
                    "options": ["is-a", "has-a", "replaces-a", "inherits-from"],
                    "answer_index": 1,
                    "explanation": "Composition models 'has-a' relationships and is often more flexible than deep inheritance.",
                }
            ],
        ),
        _unit(
            title="9.11 Special / dunder methods",
            summary="Integrate custom classes seamlessly with Python syntax (`print`, `repr`, `==`, `<`, `len`, `for`, `in`).",
            why_it_exists="Dunder (double-underscore) methods let your classes feel native and Pythonic — essential for `heapq` ordering (`__lt__`), debugging (`__repr__`), and custom containers.",
            concept_paragraphs=[
                "Implement `__str__` for human-readable output and `__repr__` for unambiguous developer debugging output. When `__eq__` is customized without `__hash__`, Python sets `__hash__ = None` (making instances unhashable).",
            ],
            analogy="Dunder methods are adapters letting your custom gadget plug straight into Python's built-in wall sockets (`len()`, `==`, `in`, `for`).",
            syntax_variations=[
                {"label": "Book Dunders", "code": "def __str__(self): return self.title\ndef __repr__(self): return f'Book(title={self.title!r}, pages={self.pages})'\ndef __len__(self): return self.pages"},
            ],
            tables=[
                {
                    "title": "Common Dunder Methods (Handbook Table)",
                    "headers": ["Method", "Common purpose"],
                    "rows": [
                        ["__init__(self, ...)", "Initialise a new instance."],
                        ["__str__(self)", "Human-readable display used by str() and print()."],
                        ["__repr__(self)", "Developer-oriented representation used by repr()."],
                        ["__eq__(self, other)", "Define equality with ==."],
                        ["__lt__(self, other)", "Define less-than ordering with <."],
                        ["__len__(self)", "Support len(obj)."],
                        ["__iter__(self), __next__(self)", "Make an object an iterator."],
                        ["__contains__(self, item)", "Customise membership testing with in."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Book supporting print, repr, and len",
                    "code": "class Book:\n    def __init__(self, title, pages):\n        self.title = title\n        self.pages = pages\n    def __str__(self):\n        return self.title\n    def __repr__(self):\n        return f\"Book(title={self.title!r}, pages={self.pages})\"\n    def __len__(self):\n        return self.pages\n\nbook = Book(\"Python Basics\", 240)\nprint(book)\nprint(repr(book))\nprint(len(book))",
                    "expected_output": "Python Basics\nBook(title='Python Basics', pages=240)\n240",
                    "line_by_line": [{"line": "f'...{self.title!r}...'", "explanation": "Uses `!r` so quotes around `title` stay clear in developer logs."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch09-t11-g1",
                    "difficulty": "medium",
                    "prompt": "Add `__lt__(self, other)` to `Book` so `sorted()` orders books by `pages`.",
                    "starter_code": "class Book:\n    def __init__(self, title, pages):\n        self.title, self.pages = title, pages\n",
                    "hints": ["`return self.pages < other.pages`."],
                    "solution": "class Book:\n    def __init__(self, title, pages):\n        self.title, self.pages = title, pages\n    def __lt__(self, other): return self.pages < other.pages\n    def __repr__(self): return f'{self.title}({self.pages})'\nprint(sorted([Book('B', 300), Book('A', 120)]))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch09-t11-i1",
                    "difficulty": "medium",
                    "prompt": "Implement `__eq__` and `__contains__` on a `WordBag(words)` class.",
                    "starter_code": "class WordBag:\n    def __init__(self, words): self.words = set(words)\n",
                    "test_hint": "`return item in self.words` inside `__contains__`.",
                    "solution": "class WordBag:\n    def __init__(self, words): self.words = set(words)\n    def __contains__(self, item): return item in self.words\n    def __eq__(self, other): return isinstance(other, WordBag) and self.words == other.words\nprint('py' in WordBag(['py', 'go']))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch09-t11-q1",
                    "type": "concept",
                    "prompt": "Which dunder method powers `len(obj)`?",
                    "options": ["__size__", "__count__", "__len__", "__length__"],
                    "answer_index": 2,
                    "explanation": "`len(obj)` invokes `obj.__len__()`.",
                }
            ],
        ),
    ],
    "py-ch10-exceptions": [
        _unit(
            title="10.1 try, except, else and finally",
            summary="Structure error handling precisely with minimal `try` blocks, specific `except`, success-only `else`, and guaranteed cleanup `finally`.",
            why_it_exists="Separating normal control flow from error recovery keeps programs resilient without swallowing bugs.",
            concept_paragraphs=[
                "`try` wraps only the risky operation. `except` catches a matching exception. `else` runs **only if `try` raised nothing**. `finally` runs **always**, making it ideal for cleanup.",
            ],
            analogy="Open a fragile jar (`try`); if it slips (`except`), grab a broom; if it opens cleanly (`else`), pour the jam; always wipe the counter (`finally`).",
            syntax_variations=[
                {"label": "Full 4-part handler", "code": "try:\n    number = int(text)\nexcept ValueError:\n    print('Enter a whole number')\nelse:\n    print('Converted:', number)\nfinally:\n    print('Done')"},
            ],
            demos=[
                {
                    "title": "All 4 clauses running on valid input",
                    "code": "text = \"42\"\ntry:\n    number = int(text)\nexcept ValueError:\n    print(\"Please provide a whole number\")\nelse:\n    print(\"Converted:\", number)\nfinally:\n    print(\"Conversion attempt finished\")",
                    "expected_output": "Converted: 42\nConversion attempt finished",
                    "line_by_line": [{"line": "else:", "explanation": "Executes because `int('42')` succeeded without raising."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch10-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Wrap `int('abc')` in `try/except ValueError/finally` and print a clear fallback message.",
                    "starter_code": "text = 'abc'\n",
                    "hints": ["Catch `ValueError` specifically."],
                    "solution": "text = 'abc'\ntry:\n    n = int(text)\nexcept ValueError:\n    print('Invalid integer')\nfinally:\n    print('Attempt complete')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch10-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Write `safe_divide(a, b)` returning `None` on `ZeroDivisionError` and `a / b` otherwise.",
                    "starter_code": "def safe_divide(a, b):\n    pass\n",
                    "test_hint": "Keep only `a / b` inside `try:`.",
                    "solution": "def safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None\nprint(safe_divide(10, 2), safe_divide(10, 0))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch10-t01-q1",
                    "type": "concept",
                    "prompt": "When does the `else:` block of a `try` statement execute?",
                    "options": ["Always", "Only when an exception occurred", "Only when the `try` block completed with no exception", "Only after `finally:`"],
                    "answer_index": 2,
                    "explanation": "`else:` runs only when `try:` succeeded without raising an exception.",
                }
            ],
        ),
        _unit(
            title="10.2 Common exceptions",
            summary="Recognize the 8 everyday Python exception types and their exact root causes instantly.",
            why_it_exists="Reading the exception class immediately pinpoints 90% of bugs before even inspecting line numbers.",
            concept_paragraphs=[
                "Notice the crisp distinction: `ValueError` = right type, bad value (`int('abc')`); `TypeError` = unsupported type (`'a' + 1`).",
            ],
            analogy="Each exception name is a specific diagnostic code on a car dashboard — faster than checking every wire.",
            syntax_variations=[
                {"label": "Specific Exceptions", "code": "except (ValueError, TypeError) as exc: ..."},
            ],
            tables=[
                {
                    "title": "Common Exceptions (Handbook Table)",
                    "headers": ["Exception", "Common cause"],
                    "rows": [
                        ["ValueError", 'A value has the right type but an invalid format or value, such as int("abc").'],
                        ["TypeError", "An operation is applied to an unsupported type."],
                        ["IndexError", "A sequence index is outside its valid range."],
                        ["KeyError", "A dictionary key is absent."],
                        ["AttributeError", "An object does not have the requested attribute."],
                        ["ZeroDivisionError", "Division or modulo by zero."],
                        ["FileNotFoundError", "A requested file does not exist."],
                        ["ImportError / ModuleNotFoundError", "An import cannot be resolved."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Catching ValueError vs KeyError",
                    "code": "for fn in [lambda: int(\"x\"), lambda: {}[\"k\"], lambda: [][0]]:\n    try:\n        fn()\n    except Exception as e:\n        print(type(e).__name__)",
                    "expected_output": "ValueError\nKeyError\nIndexError",
                    "line_by_line": [{"line": "type(e).__name__", "explanation": "Prints the exact exception class name."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch10-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Trigger and catch `AttributeError` by calling `.nonexistent()` on a string.",
                    "starter_code": "s = 'hi'\n",
                    "hints": ["Wrap `s.nonexistent()` in `try/except AttributeError:`."],
                    "solution": "try:\n    'hi'.nonexistent()\nexcept AttributeError:\n    print('Caught AttributeError')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch10-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Distinguish `int('abc')` vs `int([])` by catching each exact exception.",
                    "starter_code": "# ValueError vs TypeError\n",
                    "test_hint": "`'abc'` -> ValueError; `[]` -> TypeError.",
                    "solution": "for val in ['abc', []]:\n    try:\n        int(val)\n    except (ValueError, TypeError) as e:\n        print(repr(val), '->', type(e).__name__)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch10-t02-q1",
                    "type": "output",
                    "prompt": "Which exception does `int('hello')` raise?",
                    "options": ["TypeError", "ValueError", "KeyError", "AttributeError"],
                    "answer_index": 1,
                    "explanation": "Right type (`str`), invalid numeric format -> `ValueError`.",
                }
            ],
        ),
        _unit(
            title="10.3 Raise an exception",
            summary="Fail loudly and early with `raise ValueError(...)` whenever preconditions are violated.",
            why_it_exists="Silently returning magic numbers hides bugs far from their real origin.",
            concept_paragraphs=[
                "Validate inputs at function boundaries and raise informative exceptions when assumptions fail.",
            ],
            analogy="A bouncer checking IDs at the door instead of letting bad data corrupt the whole event inside.",
            syntax_variations=[
                {"label": "Guard Clause", "code": "if amount <= 0:\n    raise ValueError('Amount must be positive')"},
            ],
            demos=[
                {
                    "title": "Validating withdraw()",
                    "code": "def withdraw(balance, amount):\n    if amount <= 0:\n        raise ValueError(\"Amount must be positive\")\n    if amount > balance:\n        raise ValueError(\"Insufficient balance\")\n    return balance - amount\n\nprint(withdraw(200, 75))",
                    "expected_output": "125",
                    "line_by_line": [{"line": "if amount > balance: raise ...", "explanation": "Rejects overdraft immediately with clear context."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch10-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Write `sqrt_checked(x)` raising `ValueError` if `x < 0`.",
                    "starter_code": "def sqrt_checked(x):\n    pass\n",
                    "hints": ["Return `x ** 0.5` for `x >= 0`."],
                    "solution": "def sqrt_checked(x):\n    if x < 0:\n        raise ValueError('x must be non-negative')\n    return x ** 0.5\nprint(sqrt_checked(9))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch10-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Write `set_age(age)` raising `TypeError` for non-int and `ValueError` for `< 0`.",
                    "starter_code": "def set_age(age):\n    pass\n",
                    "test_hint": "Check `isinstance(age, int) and not isinstance(age, bool)`.",
                    "solution": "def set_age(age):\n    if isinstance(age, bool) or not isinstance(age, int):\n        raise TypeError('age must be int')\n    if age < 0:\n        raise ValueError('age cannot be negative')\n    return age\nprint(set_age(21))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch10-t03-q1",
                    "type": "concept",
                    "prompt": "Which keyword explicitly triggers an exception in Python?",
                    "options": ["throw", "raise", "error", "panic"],
                    "answer_index": 1,
                    "explanation": "Python uses `raise`.",
                }
            ],
        ),
        _unit(
            title="10.4 Custom exceptions",
            summary="Subclass `Exception` to signal domain-specific failures clearly (e.g., `InsufficientFundsError`).",
            why_it_exists="Callers can catch exact business errors without accidentally swallowing unrelated `ValueError` bugs.",
            concept_paragraphs=[
                "Custom exceptions are lightweight classes inheriting from `Exception` with a clear docstring.",
            ],
            analogy="Labeled alarm bells ('Overdraft Alarm' vs generic 'Noise').",
            syntax_variations=[
                {"label": "Domain Exception", "code": "class InsufficientFundsError(Exception):\n    \"\"\"Raised when an account cannot cover a withdrawal.\"\"\""},
            ],
            demos=[
                {
                    "title": "Raising and catching InsufficientFundsError",
                    "code": "class InsufficientFundsError(Exception):\n    \"\"\"Raised when an account cannot cover a withdrawal.\"\"\"\n\ndef withdraw(balance, amount):\n    if amount > balance:\n        raise InsufficientFundsError(\"Not enough money\")\n    return balance - amount\n\ntry:\n    withdraw(50, 100)\nexcept InsufficientFundsError as e:\n    print(\"Handled:\", e)",
                    "expected_output": "Handled: Not enough money",
                    "line_by_line": [{"line": "except InsufficientFundsError as e:", "explanation": "Handles only overdrafts cleanly."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch10-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Create `EmptyCartError(Exception)` and raise it from `checkout(items)` when `items` is empty.",
                    "starter_code": "# define custom exception\n",
                    "hints": ["`class EmptyCartError(Exception): pass`."],
                    "solution": "class EmptyCartError(Exception): pass\ndef checkout(items):\n    if not items: raise EmptyCartError('Cart is empty')\n    return len(items)\ntry:\n    checkout([])\nexcept EmptyCartError as e:\n    print(e)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch10-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Create a base `AcademyError(Exception)` and subclass `InvalidScoreError(AcademyError)`.",
                    "starter_code": "# exception hierarchy\n",
                    "test_hint": "Verify `isinstance(InvalidScoreError('x'), AcademyError)` is `True`.",
                    "solution": "class AcademyError(Exception): pass\nclass InvalidScoreError(AcademyError): pass\nprint(isinstance(InvalidScoreError('bad'), AcademyError))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch10-t04-q1",
                    "type": "concept",
                    "prompt": "Which base class should custom application exceptions inherit from?",
                    "options": ["BaseException", "Exception", "object", "ValueError always"],
                    "answer_index": 1,
                    "explanation": "Always inherit user-defined exceptions from `Exception` (not `BaseException`, which includes `KeyboardInterrupt`/`SystemExit`).",
                }
            ],
        ),
        _unit(
            title="10.5 Exception-handling habits",
            summary="Catch specific errors, keep `try` blocks tight, never silence with `except: pass`, and preserve context with `raise ... from exc`.",
            why_it_exists="Bad exception habits create silent data corruption that takes days to diagnose.",
            concept_paragraphs=[
                "1. Catch the most specific exception you can handle.",
                "2. Keep the `try` block small so you know exactly which operation failed.",
                "3. Never write `except: pass` to silence errors.",
                "4. Use `raise NewError(...) from exc` when translating one error into another so the original traceback stays intact.",
            ],
            analogy="Never disconnect a smoke alarm (`except: pass`) just because you dislike the beeping.",
            syntax_variations=[
                {"label": "Exception Chaining", "code": "try:\n    data = parse(raw)\nexcept ValueError as exc:\n    raise ConfigError('Bad config') from exc"},
            ],
            demos=[
                {
                    "title": "Bad vs good exception handling",
                    "code": "def parse_port(raw):\n    try:\n        port = int(raw)\n    except ValueError as exc:\n        raise RuntimeError(f\"Invalid port: {raw!r}\") from exc\n    return port\n\ntry:\n    parse_port(\"abc\")\nexcept RuntimeError as e:\n    print(e, \"| cause:\", type(e.__cause__).__name__)",
                    "expected_output": "Invalid port: 'abc' | cause: ValueError",
                    "line_by_line": [{"line": "from exc", "explanation": "Links original `ValueError` as `__cause__`."}],
                }
            ],
            common_mistakes=[
                {
                    "title": "Silencing errors with bare `except: pass`",
                    "wrong": "try:\n    risky()\nexcept:\n    pass",
                    "right": "try:\n    risky()\nexcept SpecificError as exc:\n    log(exc)",
                    "explanation": "Bare `except: pass` hides typos, `KeyboardInterrupt`, and critical bugs.",
                }
            ],
            guided_exercises=[
                {
                    "id": "ch10-t05-g1",
                    "difficulty": "easy",
                    "prompt": "Translate `KeyError` into a `ValueError('Missing field') from exc`.",
                    "starter_code": "def get_name(d):\n    try:\n        return d['name']\n    except KeyError as exc:\n        pass\n",
                    "hints": ["Use `raise ValueError('Missing field') from exc`."],
                    "solution": "def get_name(d):\n    try:\n        return d['name']\n    except KeyError as exc:\n        raise ValueError('Missing field') from exc\ntry:\n    get_name({})\nexcept ValueError as e:\n    print(e, type(e.__cause__).__name__)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch10-t05-i1",
                    "difficulty": "easy",
                    "prompt": "Shrink an oversized `try` block so only the risky `int()` conversion sits inside `try:`.",
                    "starter_code": "raw = '42'\n",
                    "test_hint": "Move post-conversion printing into `else:`.",
                    "solution": "raw = '42'\ntry:\n    n = int(raw)\nexcept ValueError:\n    print('Bad')\nelse:\n    print(n * 2)",
                }
            ],
            assessment_items=[
                {
                    "id": "ch10-t05-q1",
                    "type": "concept",
                    "prompt": "What does `raise NewError('msg') from exc` preserve?",
                    "options": ["Nothing", "The original exception chain (`__cause__`) for debugging", "It suppresses the traceback", "It retries the block"],
                    "answer_index": 1,
                    "explanation": "Exception chaining keeps the root-cause exception linked to the translated error.",
                }
            ],
        ),
    ],
    "py-ch11-files-json": [
        _unit(
            title="11.1 open() and file modes",
            summary="Always use context managers (`with open(..., encoding='utf-8')`) and understand modes `r`, `w`, `a`, `x`, `b`, `t`.",
            why_it_exists="Context managers guarantee file handles close cleanly even when exceptions happen midway.",
            concept_paragraphs=[
                "Explicitly pass `encoding='utf-8'` for portable text I/O across Windows, macOS, and Linux.",
            ],
            analogy="`with open(...)` is a self-closing vault door — guaranteed to latch shut even if you drop something inside.",
            syntax_variations=[
                {"label": "Context-managed Read/Write", "code": "with open('notes.txt', 'w', encoding='utf-8') as f:\n    f.write('Hello\\n')"},
            ],
            tables=[
                {
                    "title": "open() File Modes (Handbook Table)",
                    "headers": ["Mode", "Meaning"],
                    "rows": [
                        ["r", "Read text; the file must exist."],
                        ["w", "Write text; create or overwrite the file."],
                        ["a", "Append text to the end; create if missing."],
                        ["x", "Create a new file; fail if it already exists."],
                        ["b", "Binary mode modifier, for example rb or wb."],
                        ["t", "Text mode modifier; this is the default."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "In-memory simulation with io.StringIO",
                    "code": "import io\nbuf = io.StringIO()\nbuf.write(\"Python is useful.\\n\")\nbuf.write(\"Practice by writing code.\\n\")\nbuf.seek(0)\nprint(buf.read())",
                    "expected_output": "Python is useful.\nPractice by writing code.",
                    "line_by_line": [{"line": "buf.seek(0)", "explanation": "Rewinds cursor to the start before reading."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch11-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Identify the mode that creates a new file and **fails if it already exists**.",
                    "starter_code": "mode = ''  # pick from r, w, a, x\n",
                    "hints": ["Exclusive creation mode is `'x'`."],
                    "solution": "mode = 'x'\nprint(mode)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch11-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Write a `with open('demo.txt', 'w', encoding='utf-8')` block followed by reading it back.",
                    "starter_code": "# write then read\n",
                    "test_hint": "Use mode `'w'` then `'r'`.",
                    "solution": "with open('demo.txt', 'w', encoding='utf-8') as f:\n    f.write('hello\\n')\nwith open('demo.txt', 'r', encoding='utf-8') as f:\n    print(f.read())",
                }
            ],
            assessment_items=[
                {
                    "id": "ch11-t01-q1",
                    "type": "concept",
                    "prompt": "Which mode appends to the end of a file without overwriting existing content?",
                    "options": ["r", "w", "a", "x"],
                    "answer_index": 2,
                    "explanation": "`'a'` opens for appending (creating the file if it doesn't exist).",
                }
            ],
        ),
        _unit(
            title="11.2 Reading and writing methods",
            summary="Know when to use `read(size)`, `readline()`, `readlines()`, `write()`, and `writelines()`.",
            why_it_exists="Streaming line-by-line avoids loading multi-gigabyte files completely into RAM.",
            concept_paragraphs=[
                "`writelines(lines)` does **not** add newline characters automatically — include `'\\n'` yourself if desired.",
            ],
            analogy="Sipping through a straw (`readline` / iterating) vs pouring the whole jug at once (`read`).",
            syntax_variations=[
                {"label": "Line Iteration", "code": "for line in file:\n    print(line.strip())"},
            ],
            tables=[
                {
                    "title": "Reading & Writing Methods (Handbook Table)",
                    "headers": ["Method", "Behaviour"],
                    "rows": [
                        ["read(size=-1)", "Read all remaining content or up to size characters/bytes."],
                        ["readline()", "Read one line."],
                        ["readlines()", "Read all lines into a list."],
                        ["write(text)", "Write text and return the number of characters written."],
                        ["writelines(lines)", "Write an iterable of strings; it does not add newline characters automatically."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "writelines() newline note",
                    "code": "import io\nbuf = io.StringIO()\nbuf.writelines([\"a\", \"b\", \"c\"])\nprint(repr(buf.getvalue()))",
                    "expected_output": "'abc'",
                    "line_by_line": [{"line": "writelines(['a', 'b', 'c'])", "explanation": "No automatic `'\\n'` inserted."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch11-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Write `['one', 'two']` into `io.StringIO()` with newlines between them.",
                    "starter_code": "import io\nbuf = io.StringIO()\nlines = ['one', 'two']\n",
                    "hints": ["`buf.writelines(line + '\\n' for line in lines)`."],
                    "solution": "import io\nbuf = io.StringIO()\nlines = ['one', 'two']\nbuf.writelines(line + '\\n' for line in lines)\nprint(repr(buf.getvalue()))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch11-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Read lines one by one from `io.StringIO('a\\nb\\nc\\n')` and strip whitespace.",
                    "starter_code": "import io\nf = io.StringIO('a\\nb\\nc\\n')\n",
                    "test_hint": "`[line.strip() for line in f]`.",
                    "solution": "import io\nf = io.StringIO('a\\nb\\nc\\n')\nprint([line.strip() for line in f])",
                }
            ],
            assessment_items=[
                {
                    "id": "ch11-t02-q1",
                    "type": "output",
                    "prompt": "Does `file.writelines(['x', 'y'])` insert a newline between `'x'` and `'y'`?",
                    "options": ["Yes, always.", "No — you must include `'\\n'` yourself.", "Only on Linux.", "Only in binary mode."],
                    "answer_index": 1,
                    "explanation": "`writelines()` writes the strings verbatim with no separators.",
                }
            ],
        ),
        _unit(
            title="11.3 pathlib for file paths",
            summary="Build cross-platform file paths cleanly using `pathlib.Path` and `/` instead of fragile string concatenation.",
            why_it_exists="Works identically across Windows (`\\`) and POSIX (`/`) while exposing `.name`, `.suffix`, `.exists()`, `.read_text()`, and `.write_text()`.",
            concept_paragraphs=[
                "Join paths using the `/` operator: `Path('data') / 'students.txt'`. Create parent directories safely with `path.parent.mkdir(parents=True, exist_ok=True)`.",
            ],
            analogy="A smart address object that formats slashes properly for whatever OS runs your code.",
            syntax_variations=[
                {"label": "Pathlib API", "code": "from pathlib import Path\np = Path('data') / 'students.txt'\np.name, p.suffix, p.exists()"},
            ],
            demos=[
                {
                    "title": "Inspecting Path attributes",
                    "code": "from pathlib import Path\npath = Path(\"data\") / \"students.txt\"\nprint(path.name)\nprint(path.suffix)\nprint(path.stem)",
                    "expected_output": "students.txt\n.txt\nstudents",
                    "line_by_line": [{"line": "Path('data') / 'students.txt'", "explanation": "Overloads `/` to join path segments portably."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch11-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Extract filename, stem, and suffix from `Path('reports/2026/summary.json')`.",
                    "starter_code": "from pathlib import Path\np = Path('reports/2026/summary.json')\n",
                    "hints": ["Use `.name`, `.stem`, `.suffix`."],
                    "solution": "from pathlib import Path\np = Path('reports/2026/summary.json')\nprint(p.name, p.stem, p.suffix)",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch11-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Change the extension of `Path('notes.txt')` to `.md` using `.with_suffix('.md')`.",
                    "starter_code": "from pathlib import Path\np = Path('notes.txt')\n",
                    "test_hint": "`p.with_suffix('.md')`.",
                    "solution": "from pathlib import Path\np = Path('notes.txt')\nprint(p.with_suffix('.md'))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch11-t03-q1",
                    "type": "output",
                    "prompt": "What is `Path('a/b/file.py').suffix`?",
                    "options": ["'py'", "'.py'", "'file.py'", "'b'"],
                    "answer_index": 1,
                    "explanation": "`Path.suffix` includes the leading dot: `'.py'`.",
                }
            ],
        ),
        _unit(
            title="11.4 JSON (dumps, loads, dump, load)",
            summary="Serialize and parse structured data using `dumps`/`loads` (strings) and `dump`/`load` (file objects).",
            why_it_exists="JSON is the universal interchange format for APIs, configs, and persistence (like our Expense Tracker mini-project!).",
            concept_paragraphs=[
                "Memory trick from the handbook: the **`s`** in `dumps` / `loads` stands for **string**! Without `s`, `dump` / `load` work directly with open **file** objects.",
            ],
            analogy="Freezing live Python dicts/lists into portable text (`dumps`) and thawing them back into Python objects (`loads`).",
            syntax_variations=[
                {"label": "String vs File", "code": "text = json.dumps(obj, indent=2)\nobj = json.loads(text)\njson.dump(obj, file, indent=2)\nobj = json.load(file)"},
            ],
            tables=[
                {
                    "title": "json Functions (Handbook Table)",
                    "headers": ["Function", "Purpose"],
                    "rows": [
                        ["json.dumps(obj)", "Convert a Python object to a JSON string."],
                        ["json.loads(text)", "Parse a JSON string into a Python object."],
                        ["json.dump(obj, file)", "Write JSON data to an open file."],
                        ["json.load(file)", "Read JSON data from an open file."],
                    ],
                }
            ],
            demos=[
                {
                    "title": "Round-trip JSON serialization",
                    "code": "import json\nstudent = {\"name\": \"Asha\", \"marks\": [88, 91, 95]}\ntext = json.dumps(student, indent=2)\nprint(text)\nrestored = json.loads(text)\nprint(restored[\"name\"], restored[\"marks\"])",
                    "expected_output": "{\n  \"name\": \"Asha\",\n  \"marks\": [\n    88,\n    91,\n    95\n  ]\n}\nAsha [88, 91, 95]",
                    "line_by_line": [{"line": "json.loads(text)", "explanation": "Parses JSON text back into a Python `dict`."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch11-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Parse `'{\"city\": \"Chennai\", \"temp\": 31}'` with `json.loads` and print the city.",
                    "starter_code": "import json\nraw = '{\"city\": \"Chennai\", \"temp\": 31}'\n",
                    "hints": ["`data = json.loads(raw)`."],
                    "solution": "import json\nraw = '{\"city\": \"Chennai\", \"temp\": 31}'\nprint(json.loads(raw)['city'])",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch11-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Serialize a dict with sorted keys (`sort_keys=True`) using `json.dumps`.",
                    "starter_code": "import json\nd = {'b': 2, 'a': 1}\n",
                    "test_hint": "`json.dumps(d, sort_keys=True)`.",
                    "solution": "import json\nd = {'b': 2, 'a': 1}\nprint(json.dumps(d, sort_keys=True))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch11-t04-q1",
                    "type": "concept",
                    "prompt": "Which function parses a JSON **string** into a Python object?",
                    "options": ["json.load", "json.loads", "json.dump", "json.dumps"],
                    "answer_index": 1,
                    "explanation": "`loads` = 'load string'.",
                }
            ],
        ),
    ],
    "py-ch12-modules-packages": [
        _unit(
            title="12.1 Import styles",
            summary="Import explicitly with `import module`, `from module import name`, or clear aliases — and avoid `from module import *`.",
            why_it_exists="Explicit imports prevent silent name collisions and make every symbol's origin obvious during code reviews.",
            concept_paragraphs=[
                "Avoid wildcard imports (`from module import *`) in production code because they dump unknown names into your namespace and obscure where symbols come from.",
            ],
            analogy="Explicitly putting your own labeled tools on your desk instead of dumping someone else's entire toolbox onto your floor.",
            syntax_variations=[
                {"label": "Clean Imports", "code": "import math\nfrom math import gcd, pi\nimport collections as col"},
            ],
            demos=[
                {
                    "title": "Three clean import styles",
                    "code": "import math\nfrom math import gcd, pi\nimport collections as col\nprint(math.sqrt(81), gcd(24, 18), round(pi, 2))\nprint(col.Counter(\"banana\"))",
                    "expected_output": "9.0 6 3.14\nCounter({'a': 3, 'n': 2, 'b': 1})",
                    "line_by_line": [{"line": "import collections as col", "explanation": "Short readable alias keeping origin visible."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch12-t01-g1",
                    "difficulty": "easy",
                    "prompt": "Import `isqrt` from `math` and compute `isqrt(50)`.",
                    "starter_code": "# explicit import\n",
                    "hints": ["`from math import isqrt`."],
                    "solution": "from math import isqrt\nprint(isqrt(50))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch12-t01-i1",
                    "difficulty": "easy",
                    "prompt": "Replace `from math import *` mentally with minimal explicit imports for `gcd` and `lcm`.",
                    "starter_code": "# minimal explicit imports\n",
                    "test_hint": "`from math import gcd, lcm`.",
                    "solution": "from math import gcd, lcm\nprint(gcd(12, 18), lcm(4, 6))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch12-t01-q1",
                    "type": "concept",
                    "prompt": "Why should `from module import *` be avoided in normal application code?",
                    "options": ["It runs 10x slower.", "It pollutes the namespace and hides where names came from.", "It is removed in Python 3.", "It breaks math operations."],
                    "answer_index": 1,
                    "explanation": "Wildcard imports cause accidental shadowing and make debugging/tracing names harder.",
                }
            ],
        ),
        _unit(
            title="12.2 Create a simple module",
            summary="Split reusable helpers into separate `.py` files and import them cleanly.",
            why_it_exists="Modularity keeps programs small, testable, and free of copy-pasted code.",
            concept_paragraphs=[
                "Any `.py` file is a Python module. Placing `greet(name)` inside `helpers.py` lets `main.py` reuse it via `from helpers import greet`.",
            ],
            analogy="Putting your recipes into organized index cards instead of one giant scroll.",
            syntax_variations=[
                {"label": "helpers.py + main.py", "code": "# helpers.py\ndef greet(name): return f'Hello, {name}!'\n\n# main.py\nfrom helpers import greet\nprint(greet('Asha'))"},
            ],
            demos=[
                {
                    "title": "Conceptual module boundary",
                    "code": "def greet(name):\n    return f\"Hello, {name}!\"\nprint(greet(\"Asha\"))",
                    "expected_output": "Hello, Asha!",
                    "line_by_line": [{"line": "def greet(name):", "explanation": "Pure helper function ready to import without side effects."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch12-t02-g1",
                    "difficulty": "easy",
                    "prompt": "Write two pure helpers `square(x)` and `cube(x)` with zero top-level side effects.",
                    "starter_code": "# pure module helpers\n",
                    "hints": ["Only `def` statements — no top-level `print()`."],
                    "solution": "def square(x): return x * x\ndef cube(x): return x ** 3\nprint(square(3), cube(3))",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch12-t02-i1",
                    "difficulty": "easy",
                    "prompt": "Design a `stats_utils.py` pair of functions `mean(xs)` and `span(xs)`.",
                    "starter_code": "# design reusable functions\n",
                    "test_hint": "`span` returns `max(xs) - min(xs)`.",
                    "solution": "def mean(xs): return sum(xs) / len(xs)\ndef span(xs): return max(xs) - min(xs)\nprint(mean([2, 4, 6]), span([2, 4, 6]))",
                }
            ],
            assessment_items=[
                {
                    "id": "ch12-t02-q1",
                    "type": "concept",
                    "prompt": "What defines a module in Python?",
                    "options": ["Only C extensions", "A `.py` file containing Python definitions and statements", "Only files with a class", "A JSON file"],
                    "answer_index": 1,
                    "explanation": "Every `.py` file is a module importable by other files.",
                }
            ],
        ),
        _unit(
            title="12.3 __name__ and the main guard",
            summary="Use `if __name__ == '__main__': main()` so modules remain safely importable without triggering CLI side effects.",
            why_it_exists="Essential whenever a file serves both as a library module (imported by tests) and a runnable script.",
            concept_paragraphs=[
                "When run directly, Python sets `__name__` to `'__main__'`. When imported, Python sets `__name__` to the module's name.",
            ],
            analogy="A workshop sign that only turns on the showroom lights when a customer walks through the front door directly.",
            syntax_variations=[
                {"label": "Main Guard", "code": "def main():\n    print('Run the program')\n\nif __name__ == '__main__':\n    main()"},
            ],
            demos=[
                {
                    "title": "Inspecting __name__",
                    "code": "print(\"__name__ is:\", __name__)\ndef main():\n    print(\"Running as script\")\nif __name__ == \"__main__\":\n    main()",
                    "expected_output": "__name__ is: __main__\nRunning as script",
                    "line_by_line": [{"line": "if __name__ == '__main__':", "explanation": "False when imported by `unittest` or another module."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch12-t03-g1",
                    "difficulty": "easy",
                    "prompt": "Wrap `print('CLI started')` inside a `main()` function guarded by `if __name__ == '__main__':`.",
                    "starter_code": "print('CLI started')\n",
                    "hints": ["Move print into `def main():`."],
                    "solution": "def main():\n    print('CLI started')\nif __name__ == '__main__':\n    main()",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch12-t03-i1",
                    "difficulty": "easy",
                    "prompt": "Check what `__name__` equals inside an imported module `helpers.py` (write answer in comment).",
                    "starter_code": "# __name__ == ?\n",
                    "test_hint": "It equals `'helpers'`.",
                    "solution": "# When imported, __name__ == 'helpers'\nprint('helpers')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch12-t03-q1",
                    "type": "output",
                    "prompt": "What is `__name__` inside `utils.py` when another file runs `import utils`?",
                    "options": ["'__main__'", "'utils'", "'utils.py'", "None"],
                    "answer_index": 1,
                    "explanation": "Imported modules receive their module name (`'utils'`).",
                }
            ],
        ),
        _unit(
            title="12.4 Packages and virtual environments",
            summary="Organize modules into packages and isolate per-project dependencies using `venv` and `python -m pip`.",
            why_it_exists="Prevents dependency version conflicts across projects (exactly how this academy's `backend/.venv` works!).",
            concept_paragraphs=[
                "Packages group related modules in folders (and subpackages).",
                "Create a virtual environment with `python -m venv .venv`, activate it, and install packages with `python -m pip install <package>`.",
            ],
            analogy="Each project gets its own clean toolbox (`.venv`) instead of mixing every tool in one cluttered garage.",
            syntax_variations=[
                {"label": "Windows PowerShell", "code": "py -m venv .venv\n.venv\\Scripts\\Activate.ps1\npython -m pip install requests"},
                {"label": "macOS / Linux", "code": "python3 -m venv .venv\nsource .venv/bin/activate\npython -m pip install requests"},
            ],
            demos=[
                {
                    "title": "Checking active Python executable",
                    "code": "import sys\nprint(sys.version.split()[0])",
                    "expected_output": "3.x.x",
                    "line_by_line": [{"line": "sys.version", "explanation": "Shows the interpreter version running your code."}],
                }
            ],
            guided_exercises=[
                {
                    "id": "ch12-t04-g1",
                    "difficulty": "easy",
                    "prompt": "Print the Python major and minor version from `sys.version_info`.",
                    "starter_code": "import sys\n",
                    "hints": ["`sys.version_info.major`, `sys.version_info.minor`."],
                    "solution": "import sys\nprint(f'{sys.version_info.major}.{sys.version_info.minor}')",
                }
            ],
            independent_exercises=[
                {
                    "id": "ch12-t04-i1",
                    "difficulty": "easy",
                    "prompt": "Write out the Windows PowerShell command sequence to create, activate `.venv`, and install `pytest`.",
                    "starter_code": "# commands as comments\n",
                    "test_hint": "Use `python -m venv .venv` and `.venv\\Scripts\\Activate.ps1`.",
                    "solution": "# py -m venv .venv\n# .venv\\Scripts\\Activate.ps1\n# python -m pip install pytest\nprint('venv ready')",
                }
            ],
            assessment_items=[
                {
                    "id": "ch12-t04-q1",
                    "type": "concept",
                    "prompt": "What is the main purpose of a Python virtual environment (`.venv`)?",
                    "options": ["Speed up loops by 10x.", "Isolate installed packages per project.", "Replace Git.", "Compile Python to C."],
                    "answer_index": 1,
                    "explanation": "A virtual environment prevents conflicting dependency versions between projects.",
                }
            ],
            requires_coding_evidence=False,
        ),
    ],
}
