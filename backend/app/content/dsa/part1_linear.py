"""DSA Academy Content — Part 1: Modules 1 to 6."""

from __future__ import annotations

from app.content.dsa.builder import dsa_unit

MODULES_1_TO_6: dict[str, list[dict]] = {
    "dsa-m01-foundations": [
        dsa_unit(
            title="What are data structures and algorithms?",
            summary="Understand how organizing data (structure) and defining finite transformation steps (algorithm) combine to solve problems efficiently.",
            intuition="A program's speed and simplicity depend more on how you organize data than on micro-optimizing syntax.",
            why_it_works="Choosing a hash map instead of a list can slash runtime from minutes to milliseconds on 10^5 inputs — no faster CPU required.",
            concept_paragraphs=[
                "A **data structure** defines how values are stored, accessed, and updated (array, hash map, heap, tree, graph).",
                "An **algorithm** is a finite, unambiguous, terminating sequence of steps that transforms valid input into expected output.",
            ],
            dry_run_steps=[
                {"step": "Define goal", "state": "Find if target exists in N=10^6 items", "note": "Need fast membership lookup."},
                {"step": "Option A: list", "state": "Scan 0..N-1 -> up to 1,000,000 checks", "note": "Linear O(N)."},
                {"step": "Option B: set", "state": "Hash lookup -> ~1 bucket check", "note": "Constant average O(1)."},
            ],
            brute_force={
                "code": "def contains_slow(items, target):\n    for x in items:\n        if x == target:\n            return True\n    return False",
                "time": "O(n) per query",
                "space": "O(1)",
            },
            optimal={
                "code": "lookup = set(items)  # build once\ndef contains_fast(lookup, target):\n    return target in lookup",
                "time": "O(1) avg per query",
                "space": "O(n) preprocess",
                "expected_output": "True / False in O(1) average per lookup",
                "line_by_line": [{"line": "lookup = set(items)", "explanation": "Trades O(n) memory for O(1) average lookup speed."}],
            },
            key_insight="Data structures and algorithms are two halves of one trade-off: space, preprocessing time, query time, and simplicity.",
            edge_cases=["Empty collection", "Target absent", "Repeated queries vs single query"],
            assessment_items=[
                {
                    "id": "dsa-m01-t01-q1",
                    "type": "concept",
                    "prompt": "Why does building a `set` pay off when answering 100,000 membership queries?",
                    "options": ["Each lookup drops from O(n) to O(1) average.", "Sets use zero memory.", "Sets sort items automatically.", "Lists cannot store integers."],
                    "answer_index": 0,
                    "explanation": "One O(n) build enables O(1) average lookups thereafter.",
                }
            ],
        ),
        dsa_unit(
            title="Time and space complexity",
            summary="Count how operations and extra memory scale with input size `n`, ignoring hardware speed and constant factors.",
            intuition="Wall-clock milliseconds depend on your laptop; growth rate as `n` grows predicts whether code survives Google-scale inputs.",
            why_it_works="Drop lower-order terms and constant multipliers: `3n² + 12n + 5` behaves like `n²` when `n = 100,000`.",
            concept_paragraphs=[
                "In typical interviews, ~`10^7` simple Python operations comfortably run within a second. Use input constraints (`n <= 20`, `n <= 10^4`, `n <= 10^5`, `n <= 10^9`) to infer required complexity.",
                "**Auxiliary space** measures extra memory allocated by your algorithm (excluding input), including recursion call-stack frames!",
            ],
            dry_run_steps=[
                {"step": "n = 10", "state": "O(n)=10 | O(n log n)≈33 | O(n²)=100 | O(2^n)=1,024", "note": "Small n hides bad complexity."},
                {"step": "n = 10,000", "state": "O(n)=10^4 | O(n log n)≈1.3×10^5 | O(n²)=10^8", "note": "O(n²) begins timing out in Python!"},
                {"step": "n = 100,000", "state": "O(n)=10^5 | O(n log n)≈1.7×10^6 | O(n²)=10^10", "note": "Must be O(n log n) or better."},
            ],
            tables=[
                {
                    "title": "Constraint-to-Complexity Guide (Interviews)",
                    "headers": ["Max Constraint n", "Target Time Complexity", "Typical Patterns"],
                    "rows": [
                        ["n <= 12", "O(n!)", "Permutations, TSP backtracking"],
                        ["n <= 20", "O(2^n)", "Subsets, bitmask DP"],
                        ["n <= 500", "O(n³)", "Floyd-Warshall, interval DP"],
                        ["n <= 5,000", "O(n²)", "2D DP, pair checks"],
                        ["n <= 10^5", "O(n log n) or O(n)", "Sorting, heap, binary search, two pointers, hashing"],
                        ["n <= 10^9", "O(log n) or O(1)", "Binary search on answer, math formulas"],
                    ],
                }
            ],
            optimal={
                "code": "def has_duplicate_pair(nums):\n    seen = set()\n    for x in nums:\n        if x in seen:\n            return True\n        seen.add(x)\n    return False",
                "time": "O(n) avg",
                "space": "O(n)",
            },
            brute_force={
                "code": "def has_duplicate_slow(nums):\n    n = len(nums)\n    for i in range(n):\n        for j in range(i + 1, n):\n            if nums[i] == nums[j]:\n                return True\n    return False",
                "time": "O(n²)",
                "space": "O(1)",
            },
            key_insight="Read input constraints first — they practically tell you the intended Big-O family.",
            edge_cases=["Don't forget recursion stack depth in space complexity", "Output array space vs auxiliary space"],
            assessment_items=[
                {
                    "id": "dsa-m01-t02-q1",
                    "type": "concept",
                    "prompt": "If `n <= 10^5`, which worst-case time complexity is typically TOO slow in Python?",
                    "options": ["O(n)", "O(n log n)", "O(n²)", "O(log n)"],
                    "answer_index": 2,
                    "explanation": "(10^5)^2 = 10^10 operations — far above Python's ~10^7 ops/sec budget.",
                }
            ],
        ),
        dsa_unit(
            title="Big-O, Big-Theta and Big-Omega",
            summary="Distinguish asymptotic upper bound (Big-O), lower bound (Big-Ω), and tight bound (Big-Θ).",
            intuition="Think of stating a speed bound for a trip: 'at most 60 min' (O), 'at least 30 min' (Ω), 'around 40 min tight' (Θ).",
            why_it_works="Big-O protects against worst-case surprises; Big-Θ precisely describes exact growth rate when upper and lower bounds match.",
            concept_paragraphs=[
                "**Big-O `O(g(n))`**: asymptotic upper bound (`f(n) <= c·g(n)` for large `n`).",
                "**Big-Omega `Ω(g(n))`**: asymptotic lower bound (`f(n) >= c·g(n)`).",
                "**Big-Theta `Θ(g(n))`**: tight bound — holds when `f(n)` is BOTH `O(g(n))` and `Ω(g(n))`.",
            ],
            dry_run_steps=[
                {"step": "f(n) = 3n + 5", "state": "Upper: O(n), O(n²)", "note": "Both are valid upper bounds, though O(n) is tightest."},
                {"step": "Lower bound", "state": "Ω(n), Ω(1)", "note": "Always grows at least linearly."},
                {"step": "Tight bound", "state": "Θ(n)", "note": "Upper and lower match!"},
            ],
            key_insight="In interviews, 'Big-O' usually means 'tightest worst-case upper bound' — stating the difference accurately shows strong CS fundamentals.",
            edge_cases=["Sorting comparison lower bound is Ω(n log n)"],
            assessment_items=[
                {
                    "id": "dsa-m01-t03-q1",
                    "type": "concept",
                    "prompt": "When is `f(n) = Θ(g(n))` true?",
                    "options": ["When f(n) is only O(g(n)).", "When f(n) is both O(g(n)) and Ω(g(n)).", "When f(n) is strictly smaller than g(n).", "When n < 10."],
                    "answer_index": 1,
                    "explanation": "Big-Θ sandwiches `f(n)` tightly from above and below.",
                }
            ],
            requires_coding_evidence=False,
        ),
        dsa_unit(
            title="Best, average and worst cases",
            summary="Analyze how input ordering changes runtime independently of Big-O/Ω/Θ notation.",
            intuition="Linear search finds element 0 immediately (best case O(1)), scans half on average (O(n)), and scans everything when absent (worst case O(n)).",
            why_it_works="Never confuse notation (`O/Ω/Θ`) with case (`best/avg/worst`) — you can state Big-O of the *best* case too!",
            concept_paragraphs=[
                "Insertion sort: best case `O(n)` on already-sorted input; worst case `O(n²)` on reverse-sorted input.",
                "Quicksort: average `O(n log n)` with random pivots; worst case `O(n²)` with pathological pivots.",
            ],
            dry_run_steps=[
                {"step": "Target at index 0", "state": "1 comparison", "note": "Best case = O(1)."},
                {"step": "Target random", "state": "~n/2 comparisons", "note": "Average case = O(n)."},
                {"step": "Target absent", "state": "n comparisons", "note": "Worst case = O(n)."},
            ],
            key_insight="Interviews almost always judge solutions by **worst-case** (or expected average for hash maps/randomized pivots).",
            assessment_items=[
                {
                    "id": "dsa-m01-t04-q1",
                    "type": "concept",
                    "prompt": "What is the best-case time complexity of linear search?",
                    "options": ["O(n)", "O(1)", "O(log n)", "O(n²)"],
                    "answer_index": 1,
                    "explanation": "If the target sits at index 0, one comparison succeeds immediately.",
                }
            ],
            requires_coding_evidence=False,
        ),
        dsa_unit(
            title="Amortized analysis",
            summary="Understand why Python `list.append()` is `O(1)` amortized even though resizing occasionally copies `n` elements.",
            intuition="Saving a dollar every day makes paying a big rent bill once a month feel cheap on average.",
            why_it_works="When a dynamic array doubles its capacity (`1 -> 2 -> 4 -> 8 -> ... -> n`), the total copy work across `n` appends is `1 + 2 + 4 + ... + n < 2n = O(n)`, so each append averages `< 2` copies = **`O(1)` amortized**.",
            concept_paragraphs=[
                "Three common methods: **Aggregate** (total cost / `n`), **Accounting** (prepaid credits), and **Potential** (stored energy function).",
                "Another classic example: a **monotonic stack** or **sliding window** — the inner `while` loop can run many times on one step, yet each element is pushed once and popped at most once, so total work is `O(n)`!",
            ],
            dry_run_steps=[
                {"step": "Append 1..4", "state": "cap: 1->2->4, copies: 1+2=3", "note": "Occasional resize."},
                {"step": "Append 5..8", "state": "cap: 4->8, copies: 4", "note": "Total copies = 7 for 8 appends."},
                {"step": "Divide by n", "state": "Total copy work < 2n -> O(1) avg", "note": "Geometric series sums to < 2n."},
            ],
            key_insight="Always ask: 'How many total times can ANY element enter and leave this structure across the entire run?'",
            assessment_items=[
                {
                    "id": "dsa-m01-t05-q1",
                    "type": "concept",
                    "prompt": "Why is `list.append()` O(1) amortized when capacity grows geometrically (e.g. doubling)?",
                    "options": ["Resizes never happen.", "Geometric resize copies sum to O(n) across n appends.", "Python uses linked lists.", "It skips copying elements."],
                    "answer_index": 1,
                    "explanation": "Total copy work across `n` appends is `< 2n`, averaging `O(1)` per append.",
                }
            ],
            requires_coding_evidence=False,
        ),
        dsa_unit(
            title="Recursion, recursion tree and call stack",
            summary="Visualize branching recursion trees (e.g. Fibonacci `O(2^n)`) and active call-stack depth (`O(n)`).",
            intuition="Tree size = **time complexity** (total nodes/calls). Tree height = **space complexity** (max simultaneous frames on the stack).",
            why_it_works="Seeing overlapping subproblems in `fib(5)`'s recursion tree directly unlocks Dynamic Programming!",
            concept_paragraphs=[
                "Every recursive call allocates one stack frame. Linear recursion (`factorial(n)`) has `n` nodes and height `n`. Branching recursion (`fib(n)`) has `~2^n` nodes and height `n`!",
            ],
            dry_run_steps=[
                {"step": "Call fib(4)", "state": "Branches into fib(3) + fib(2)", "note": "Stack depth 1."},
                {"step": "Inside fib(3)", "state": "Branches into fib(2) + fib(1)", "note": "Notice fib(2) is computed TWICE!"},
                {"step": "Tree summary", "state": "Nodes ≈ O(2^n), max height = n", "note": "Time O(2^n), Space O(n)."},
            ],
            brute_force={"code": "def fib(n):\n    if n <= 1: return n\n    return fib(n - 1) + fib(n - 2)", "time": "O(2^n)", "space": "O(n) stack"},
            optimal={"code": "from functools import cache\n@cache\ndef fib(n):\n    if n <= 1: return n\n    return fib(n - 1) + fib(n - 2)", "time": "O(n)", "space": "O(n)"},
            key_insight="Recursion Tree: **Total nodes = Time**, **Max depth = Stack Space**.",
            assessment_items=[
                {
                    "id": "dsa-m01-t06-q1",
                    "type": "concept",
                    "prompt": "In a recursion tree analysis, what represents the auxiliary stack space complexity?",
                    "options": ["Total number of nodes in the tree", "Maximum height (depth) of the tree", "Number of leaf nodes", "Root value"],
                    "answer_index": 1,
                    "explanation": "Only one root-to-leaf path lives on the call stack at any instant.",
                }
            ],
        ),
        dsa_unit(
            title="Mathematical analysis of algorithms",
            summary="Use summations, logs (`halving = O(log n)`), and Master Theorem intuition to derive complexity fast.",
            intuition="Recognize recurring loop shapes immediately: `i += 1` (`n`), `i *= 2` (`log n`), `for j in range(i)` (`n(n-1)/2 = O(n²)`), divide-in-half + linear merge (`O(n log n)`).",
            why_it_works="Geometric & arithmetic series let you evaluate nested loops accurately without guessing.",
            concept_paragraphs=[
                "Useful identities: `1 + 2 + ... + n = n(n+1)/2 = O(n²)`. `1 + 1/2 + 1/3 + ... + 1/n ≈ ln(n)` (harmonic series, used in Sieve / divisor loops!).",
                "Divide-and-conquer recurrence: `T(n) = 2T(n/2) + O(n) => O(n log n)` (Merge Sort). `T(n) = T(n/2) + O(1) => O(log n)` (Binary Search).",
            ],
            dry_run_steps=[
                {"step": "Halving loop", "state": "n -> n/2 -> n/4 -> ... -> 1", "note": "Takes log2(n) steps."},
                {"step": "Triangular nested loop", "state": "1 + 2 + ... + n = n(n+1)/2", "note": "Still O(n²), NOT O(n)!"},
                {"step": "Harmonic loop", "state": "n/1 + n/2 + ... + n/n", "note": "O(n log n)."},
            ],
            key_insight="Knowing 4 core sums (arithmetic, geometric, harmonic, log) solves 95% of interview complexity proofs.",
            assessment_items=[
                {
                    "id": "dsa-m01-t07-q1",
                    "type": "output",
                    "prompt": "What is the complexity of:\n```python\nfor i in range(1, n + 1):\n    for j in range(i, n + 1, i):\n        pass\n```",
                    "options": ["O(n)", "O(n log n)", "O(n²)", "O(log n)"],
                    "answer_index": 1,
                    "explanation": "Inner loop runs `n/i` times -> `n(1 + 1/2 + ... + 1/n) = O(n log n)` (harmonic series).",
                }
            ],
            requires_coding_evidence=False,
        ),
    ],
    "dsa-m02-arrays-strings": [
        dsa_unit(
            title="Array operations, searching and traversal",
            summary="Use contiguous O(1) indexing and single-pass scans while watching out for O(n) front insert/delete.",
            intuition="Arrays store elements back-to-back in memory, making index math instant (`base + i * size`) and middle shifts expensive.",
            why_it_works="Single-pass traversal patterns (`min`, `max`, running best, in-place write pointer) solve dozens of Easy/Medium problems in O(n) time and O(1) space.",
            dry_run_steps=[
                {"step": "Start", "state": "nums = [3, 1, 7, 2], best = 3", "note": "Initialize from index 0 (handles negatives!)."},
                {"step": "Scan i=1..3", "state": "1->3, 7->7, 2->7", "note": "One clean pass."},
                {"step": "Result", "state": "max = 7", "note": "O(n) time, O(1) space."},
            ],
            optimal={"code": "def find_max(nums):\n    if not nums: raise ValueError('empty')\n    best = nums[0]\n    for x in nums[1:]:\n        if x > best:\n            best = x\n    return best", "time": "O(n)", "space": "O(1)"},
            key_insight="Always initialize running min/max to `nums[0]` (or `±math.inf`), never to `0`!",
            edge_cases=["Empty array", "Single element", "All negative values"],
            assessment_items=[
                {"id": "dsa-m02-t01-q1", "type": "concept", "prompt": "Why is initializing `best = 0` dangerous when finding the max of an array?", "options": ["It returns 0 instead of the largest negative when all items are negative.", "It causes IndexError.", "It doubles memory.", "It skips index 0."], "answer_index": 0, "explanation": "For `[-5, -2, -9]`, `best = 0` wrongly returns `0`."}
            ],
        ),
        dsa_unit(
            title="Prefix sums and difference arrays",
            summary="Precompute cumulative sums for **O(1) range sum queries**, and use difference arrays for **O(1) range updates**.",
            intuition="If you know total distance from home to mile 10 (`pref[10]`) and mile 4 (`pref[4]`), the stretch between them is simply `pref[10] - pref[4]`.",
            why_it_works="Padding `pref` with a leading `0` (`len = n + 1`) eliminates special cases for `l == 0`: `sum(l..r) = pref[r + 1] - pref[l]`.",
            dry_run_steps=[
                {"step": "Input", "state": "nums = [2, 4, 1, 3]", "note": "Want sum of indices [1..3] (4+1+3=8)."},
                {"step": "Build pref", "state": "pref = [0, 2, 6, 7, 10]", "note": "pref[i+1] = pref[i] + nums[i]."},
                {"step": "Query [1..3]", "state": "pref[4] - pref[1] = 10 - 2 = 8", "note": "O(1) query!"},
            ],
            brute_force={"code": "def range_sum(nums, l, r):\n    return sum(nums[l:r+1])", "time": "O(n) per query", "space": "O(1)"},
            optimal={"code": "def build_prefix(nums):\n    pref = [0]\n    for x in nums:\n        pref.append(pref[-1] + x)\n    return pref\n# range sum [l..r] inclusive:\n# pref[r + 1] - pref[l]", "time": "O(n) build, O(1) query", "space": "O(n)"},
            key_insight="Combine **Prefix Sum + Hash Map** to count subarrays summing to `k` in O(n) even with negative numbers!",
            edge_cases=["Empty array", "Single element range `l == r`", "Negative numbers (breaks sliding window, prefix sum still works!)"],
            linked_problem_slugs=["subarray-sum-equals-k"],
            assessment_items=[
                {"id": "dsa-m02-t02-q1", "type": "output", "prompt": "With `pref = [0, 3, 8, 10]` (built from `[3, 5, 2]`), what is `sum(nums[1..2])`?", "options": ["pref[2]-pref[1]=5", "pref[3]-pref[1]=7", "pref[3]-pref[0]=10", "pref[2]-pref[0]=8"], "answer_index": 1, "explanation": "`nums[1] + nums[2] = 5 + 2 = 7 = pref[3] - pref[1]`."}
            ],
        ),
        dsa_unit(
            title="Two pointers",
            summary="Replace O(n²) pair loops with two coordinated indices moving monotonically across sorted arrays or palindromes.",
            intuition="If `nums[l] + nums[r]` is too big in a sorted array, lowering `r` is the only move that can reduce the sum; if too small, raising `l` is the only move that can increase it.",
            why_it_works="Each pointer moves in one direction at most `n` times total -> guaranteed `O(n)` time and `O(1)` extra space!",
            dry_run_steps=[
                {"step": "Start", "state": "nums=[1,2,4,7,11], target=9, l=0, r=4", "note": "1+11=12 > 9 -> r--."},
                {"step": "Step 2", "state": "l=0, r=3 -> 1+7=8 < 9", "note": "Too small -> l++."},
                {"step": "Step 3", "state": "l=1, r=3 -> 2+7=9 == target", "note": "Found (1, 3)!"},
            ],
            brute_force={"code": "def two_sum_sorted_slow(nums, target):\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            if nums[i] + nums[j] == target:\n                return [i, j]", "time": "O(n²)", "space": "O(1)"},
            optimal={"code": "def two_sum_sorted(nums, target):\n    l, r = 0, len(nums) - 1\n    while l < r:\n        s = nums[l] + nums[r]\n        if s == target: return [l, r]\n        if s < target: l += 1\n        else: r -= 1\n    return []", "time": "O(n)", "space": "O(1)"},
            key_insight="Use opposite-ends pointers for sorted pair/palindrome problems; fast/slow pointers for in-place filtering or cycle checks.",
            edge_cases=["Duplicate values", "Array length < 2", "No valid pair"],
            linked_problem_slugs=["two-sum-ii-sorted", "valid-palindrome"],
            assessment_items=[
                {"id": "dsa-m02-t03-q1", "type": "concept", "prompt": "What prerequisite is required for the opposite-ends Two Sum two-pointer approach?", "options": ["The array must be sorted.", "All elements must be positive.", "Length must be even.", "No duplicates allowed."], "answer_index": 0, "explanation": "Monotonic sorting guarantees moving `l` increases the sum and moving `r` decreases it."}
            ],
        ),
        dsa_unit(
            title="Sliding window",
            summary="Maintain a valid contiguous window `[l..r]` expanding `r` and shrinking `l` to solve subarray/substring problems in O(n).",
            intuition="Avoid recomputing the entire window sum or character counts from scratch — just add the entering element and remove the leaving element!",
            why_it_works="Both `l` and `r` only move right, so every element enters and leaves the window at most once (`O(n)` amortized).",
            dry_run_steps=[
                {"step": "Init", "state": "s='abcabcbb', seen={}, l=0, best=0", "note": "Find longest unique substring."},
                {"step": "r=0..2", "state": "window='abc', best=3", "note": "All unique."},
                {"step": "r=3 ('a')", "state": "Duplicate! jump l=1, window='bca', best=3", "note": "O(1) slide."},
            ],
            optimal={"code": "def longest_unique(s: str) -> int:\n    last = {}\n    l = best = 0\n    for r, ch in enumerate(s):\n        if ch in last and last[ch] >= l:\n            l = last[ch] + 1\n        last[ch] = r\n        best = max(best, r - l + 1)\n    return best", "time": "O(n)", "space": "O(min(n, alphabet))"},
            key_insight="Fixed-size window: maintain `r - l + 1 == k`. Variable window: expand `r`, shrink `l` while invariant breaks (or holds).",
            edge_cases=["Empty string", "All identical chars", "Negative numbers break positive-sum shrinking!"],
            linked_problem_slugs=["longest-substring-no-repeat"],
            assessment_items=[
                {"id": "dsa-m02-t04-q1", "type": "concept", "prompt": "When does variable-size 'sum <= k' sliding window FAIL?",
                "options": ["When array has negative numbers.", "When array is sorted.", "When k is large.", "When elements repeat."],
                "answer_index": 0,
                "explanation": "Negatives destroy monotonicity (shrinking could increase the sum); use Prefix Sum + Hash Map instead."}
            ],
        ),
        dsa_unit(
            title="Kadane's algorithm",
            summary="Find the maximum subarray sum in one O(n) pass with O(1) space using a local DP decision.",
            intuition="At each element `x`, ask: 'Is it better to extend the best subarray ending at `i-1`, or start fresh at `x`?'",
            why_it_works="If the running prefix sum becomes negative, carrying it forward only hurts future elements — dropping it is strictly optimal.",
            dry_run_steps=[
                {"step": "Init", "state": "nums=[-2, 1, -3, 4, -1, 2, 1], cur=-2, best=-2", "note": "Start at nums[0]."},
                {"step": "x=1", "state": "cur = max(1, -2+1) = 1, best=1", "note": "Drop negative prefix!"},
                {"step": "x=4,-1,2,1", "state": "cur climbs 4->3->5->6, best=6", "note": "Subarray [4,-1,2,1] = 6."},
            ],
            brute_force={"code": "def max_sub_slow(nums):\n    best = nums[0]\n    for i in range(len(nums)):\n        s = 0\n        for j in range(i, len(nums)):\n            s += nums[j]; best = max(best, s)\n    return best", "time": "O(n²)", "space": "O(1)"},
            optimal={"code": "def max_subarray(nums):\n    cur = best = nums[0]\n    for x in nums[1:]:\n        cur = max(x, cur + x)\n        best = max(best, cur)\n    return best", "time": "O(n)", "space": "O(1)"},
            key_insight="Kadane's is just space-optimized 1D DP: `cur = max(x, cur + x)`.",
            edge_cases=["All negative numbers (must return max single element, NOT 0!)", "Single element"],
            linked_problem_slugs=["maximum-subarray-kadane"],
            assessment_items=[
                {"id": "dsa-m02-t05-q1", "type": "output", "prompt": "What does Kadane's algorithm return for `[-5, -2, -8]`?", "options": ["0", "-2", "-5", "-15"], "answer_index": 1, "explanation": "Non-empty maximum subarray is `[-2]` -> `-2`."}
            ],
        ),
        dsa_unit(
            title="Matrix problems",
            summary="Master boundary shrinking (spiral order), in-place transpose+reverse (90° rotation), and 4-direction DFS/BFS offsets.",
            intuition="Avoid messy special cases by maintaining explicit `top, bottom, left, right` borders or a `DIRS = [(1,0), (-1,0), (0,1), (0,-1)]` table.",
            dry_run_steps=[
                {"step": "Rotate 90° CW", "state": "Step 1: Transpose (swap m[i][j], m[j][i])", "note": "Only loop j > i!"},
                {"step": "Step 2", "state": "Reverse every row", "note": "In-place O(1) extra space!"},
            ],
            optimal={"code": "def rotate_90_cw(matrix):\n    n = len(matrix)\n    for i in range(n):\n        for j in range(i + 1, n):\n            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]\n    for row in matrix:\n        row.reverse()", "time": "O(n²)", "space": "O(1)"},
            key_insight="Rotate 90° CW = Transpose + Reverse rows. Rotate 90° CCW = Reverse rows + Transpose.",
            edge_cases=["1x1 matrix", "Rectangular (m != n) matrices", "Empty matrix"],
            assessment_items=[
                {"id": "dsa-m02-t06-q1", "type": "concept", "prompt": "When transposing a square matrix in place, why must the inner loop start at `j = i + 1`?", "options": ["Starting at 0 swaps every pair twice (restoring the original!).", "To skip the last row.", "To save memory.", "Python requires it."], "answer_index": 0, "explanation": "Swapping `(i, j)` and `(j, i)` twice cancels out."}
            ],
        ),
        dsa_unit(
            title="String manipulation and frequency counting",
            summary="Solve anagram, palindrome, and character-window problems cleanly with `Counter` or fixed 26-slot frequency arrays.",
            intuition="Two strings are anagrams iff they share identical character counts — sorting takes `O(n log n)`, counting takes **`O(n)`**.",
            dry_run_steps=[
                {"step": "Compare 'eat' vs 'tea'", "state": "Counter('eat') == Counter('tea')", "note": "Both {'e':1, 'a':1, 't':1}."},
                {"step": "Group key", "state": "tuple(counts[26])", "note": "Hashable O(L) key instead of O(L log L) sort!"},
            ],
            optimal={"code": "from collections import Counter\ndef is_anagram(s: str, t: str) -> bool:\n    return Counter(s) == Counter(t)", "time": "O(n)", "space": "O(1) bounded alphabet"},
            key_insight="For fixed lowercase ASCII, a 26-int array converted to `tuple()` is a fast O(L) hash key.",
            edge_cases=["Different lengths (return False early)", "Case sensitivity", "Unicode / punctuation"],
            linked_problem_slugs=["group-anagrams"],
            assessment_items=[
                {"id": "dsa-m02-t07-q1", "type": "concept", "prompt": "What is the time complexity of comparing two strings of length `n` with `Counter(s) == Counter(t)`?", "options": ["O(n log n)", "O(n)", "O(n²)", "O(log n)"], "answer_index": 1, "explanation": "Building and comparing frequency dictionaries is linear in string length."}
            ],
        ),
    ],
    "dsa-m03-hashing": [
        dsa_unit(
            title="Hash tables, hash maps and hash sets",
            summary="Understand how hash functions map keys into bucket arrays for O(1) average insert, delete, and lookup.",
            intuition="Instead of searching linearly, compute `index = hash(key) % capacity` and jump directly to that slot.",
            dry_run_steps=[
                {"step": "Insert 'apple'", "state": "hash('apple') % 8 = 3", "note": "Place at bucket 3."},
                {"step": "Lookup 'apple'", "state": "hash('apple') % 8 = 3", "note": "Direct jump -> O(1) avg!"},
            ],
            key_insight="Trading O(n) space for a hash map is the #1 optimization technique in coding interviews.",
            assessment_items=[
                {"id": "dsa-m03-t01-q1", "type": "concept", "prompt": "Average time complexity for `dict` lookup in Python?", "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"], "answer_index": 0, "explanation": "Hash table lookup is O(1) on average."}
            ],
            requires_coding_evidence=False,
        ),
        dsa_unit(
            title="Collision concepts",
            summary="Understand chaining vs open addressing and load factor resizing.",
            intuition="When two distinct keys land in the same bucket, the table needs a tidy rule to store both without losing either.",
            concept_paragraphs=[
                "**Chaining:** each bucket holds a linked list/list of entries. **Open addressing (probing):** search alternative slots inside the table (CPython dicts use compact open addressing with perturbation probing).",
                "**Load factor** (`items / buckets`): when too full, the table resizes (doubles) and rehashes so operations stay O(1) amortized.",
            ],
            dry_run_steps=[
                {"step": "Collision at bucket 3", "state": "k1 hashes to 3, k2 also hashes to 3", "note": "Probe next slot or chain."},
                {"step": "High load factor", "state": "Resize & rehash when > ~2/3 full", "note": "Restores short probe chains."},
            ],
            key_insight="Good hash functions + resizing keep expected chain/probe length `O(1)`.",
            assessment_items=[
                {"id": "dsa-m03-t02-q1", "type": "concept", "prompt": "What does a hash table do when its load factor exceeds the threshold?",
                "options": ["Drops old keys", "Allocates a larger bucket array and rehashes entries", "Switches to bubble sort", "Raises KeyError"],
                "answer_index": 1,
                "explanation": "Rehashing into a larger array maintains O(1) average lookup."}
            ],
            requires_coding_evidence=False,
        ),
        dsa_unit(
            title="Frequency maps",
            summary="Count occurrences in O(n) to unlock anagram, majority, and subarray problems.",
            intuition="Convert messy repeated scanning into a single `counts` dictionary.",
            optimal={"code": "from collections import Counter\ndef top_char(s: str) -> str:\n    return Counter(s).most_common(1)[0][0]", "time": "O(n)", "space": "O(k)"},
            dry_run_steps=[{"step": "Count", "state": "'abca' -> {'a':2, 'b':1, 'c':1}", "note": "One linear pass."}],
            key_insight="Think `Counter` / `defaultdict(int)` whenever a prompt mentions 'count', 'frequency', 'duplicate', or 'majority'.",
            assessment_items=[
                {"id": "dsa-m03-t03-q1", "type": "output", "prompt": "What does `Counter('aab') == Counter('aba')` evaluate to?", "options": ["True", "False", "TypeError", "None"], "answer_index": 0, "explanation": "Counters compare key-count equality regardless of order."}
            ],
        ),
        dsa_unit(
            title="Grouping and lookup patterns",
            summary="Master Two-Sum complement lookup and `defaultdict(list)` signature grouping.",
            intuition="Ask: 'As I visit element `x`, what *previous* value would complete my answer?' Store seen values in a dict so checking takes O(1).",
            brute_force={"code": "def two_sum_slow(nums, target):\n    for i in range(len(nums)):\n        for j in range(i + 1, len(nums)):\n            if nums[i] + nums[j] == target:\n                return [i, j]", "time": "O(n²)", "space": "O(1)"},
            optimal={"code": "def two_sum(nums, target):\n    seen = {}\n    for i, x in enumerate(nums):\n        need = target - x\n        if need in seen:\n            return [seen[need], i]\n        seen[x] = i\n    return []", "time": "O(n)", "space": "O(n)"},
            dry_run_steps=[
                {"step": "nums=[2,7,11,15], target=9", "state": "i=0, x=2 -> need=7 not in {} -> seen={2:0}", "note": "Store AFTER checking (avoids reusing same element!)."},
                {"step": "i=1, x=7", "state": "need=2 IN seen -> return [0, 1]", "note": "Single pass O(n)!"},
            ],
            key_insight="Check complement BEFORE inserting current element so you never pair an element with itself.",
            linked_problem_slugs=["two-sum-hashmap", "group-anagrams"],
            assessment_items=[
                {"id": "dsa-m03-t04-q1", "type": "concept", "prompt": "In single-pass Two Sum, why check `if target - x in seen:` BEFORE storing `seen[x] = i`?", "options": ["To avoid matching an element with itself when `2 * x == target`.", "To save memory.", "To keep dict sorted.", "Because Python forbids storing first."], "answer_index": 0, "explanation": "Inserting first would falsely match `nums[i]` with itself if `target == 2 * nums[i]`."}
            ],
        ),
    ],
    "dsa-m04-searching-sorting": [
        dsa_unit(
            title="Linear and binary search",
            summary="Halve sorted search spaces every iteration for O(log n) lookup using overflow-safe midpoint logic.",
            intuition="Guessing a number from 1 to 1,000,000 takes at most 20 yes/no guesses when you always guess the middle!",
            dry_run_steps=[
                {"step": "Init", "state": "arr=[2,5,8,12,16,23], target=16, l=0, r=5", "note": "mid=2 (8 < 16) -> l=3."},
                {"step": "Step 2", "state": "l=3, r=5, mid=4 (16 == 16)", "note": "Found at index 4!"},
            ],
            optimal={"code": "def binary_search(nums, target):\n    l, r = 0, len(nums) - 1\n    while l <= r:\n        mid = l + (r - l) // 2\n        if nums[mid] == target: return mid\n        if nums[mid] < target: l = mid + 1\n        else: r = mid - 1\n    return -1", "time": "O(log n)", "space": "O(1)"},
            key_insight="Keep your loop invariant crisp (`while l <= r:` for inclusive `[l, r]`). Use `bisect_left` when hunting the first index >= target.",
            edge_cases=["Empty array", "Target < min or > max", "Duplicates (need first/last occurrence)"],
            linked_problem_slugs=["binary-search-classic"],
            assessment_items=[
                {"id": "dsa-m04-t01-q1", "type": "output", "prompt": "Max iterations for binary search on `1,000,000` sorted elements?", "options": ["~20", "~100", "~1,000", "~500,000"], "answer_index": 0, "explanation": "2^20 = 1,048,576, so at most 20 halvings."}
            ],
        ),
        dsa_unit(
            title="Binary search on answers",
            summary="Search the **monotonic answer space** (`FFFFTTTT`) using a fast `can(mid)` feasibility predicate.",
            intuition="You don't need a sorted input array! Whenever 'if speed X works, every speed > X also works', you can binary search for the *minimum valid X*.",
            dry_run_steps=[
                {"step": "Space", "state": "lo=1, hi=max(piles)", "note": "Feasibility is monotonic: F F F T T T."},
                {"step": "Check mid", "state": "if can(mid): hi = mid else lo = mid + 1", "note": "Converges to first True!"},
            ],
            optimal={"code": "def min_feasible(lo, hi, can):\n    while lo < hi:\n        mid = (lo + hi) // 2\n        if can(mid):\n            hi = mid\n        else:\n            lo = mid + 1\n    return lo", "time": "O(log(range) * T(can))", "space": "O(1)"},
            key_insight="Trigger phrases: 'minimum maximum', 'maximum minimum', 'smallest capacity/speed that succeeds'.",
            linked_problem_slugs=["koko-eating-bananas"],
            assessment_items=[
                {"id": "dsa-m04-t02-q1", "type": "concept", "prompt": "What property MUST the feasibility check `can(x)` satisfy for Binary Search on Answers?", "options": ["Monotonicity (all False then all True, or vice versa).", "Always O(1).", "Linear input size.", "Sorted input array."], "answer_index": 0, "explanation": "Without monotonicity, discarding half the answer space could drop the true optimum."}
            ],
        ),
        dsa_unit(
            title="Bubble, selection and insertion sort",
            summary="Understand the O(n²) foundational sorts — especially why Insertion Sort shines on nearly sorted or tiny arrays (used inside Timsort!).",
            intuition="Bubble pushes max right each pass; Selection picks min into front; Insertion slides each new card into its sorted hand.",
            dry_run_steps=[
                {"step": "Insertion on [4, 2, 5, 1]", "state": "i=1: [2, 4, 5, 1]", "note": "Insert 2 before 4."},
                {"step": "i=3", "state": "[1, 2, 4, 5]", "note": "Best case O(n) if already sorted!"},
            ],
            optimal={"code": "def insertion_sort(a):\n    for i in range(1, len(a)):\n        key = a[i]; j = i - 1\n        while j >= 0 and a[j] > key:\n            a[j + 1] = a[j]; j -= 1\n        a[j + 1] = key\n    return a", "time": "O(n²) worst, O(n) best", "space": "O(1)"},
            key_insight="Insertion sort is stable, in-place, and adaptive — that's why Python's Timsort uses it on small runs.",
            assessment_items=[
                {"id": "dsa-m04-t03-q1", "type": "concept", "prompt": "Which O(n²) sort runs in O(n) on already-sorted input?", "options": ["Selection sort", "Insertion sort", "Heap sort", "Counting sort"], "answer_index": 1, "explanation": "Insertion sort's inner while loop exits immediately when input is already sorted."}
            ],
        ),
        dsa_unit(
            title="Merge sort and quick sort",
            summary="Contrast guaranteed-O(n log n) stable **Merge Sort** with in-place average-O(n log n) **Quick Sort**.",
            intuition="Merge sort splits first and does the hard work merging; Quick sort partitions first around a pivot and needs no merge!",
            dry_run_steps=[
                {"step": "Merge Sort", "state": "Divide to singles -> merge sorted halves", "note": "Guaranteed O(n log n), stable, O(n) aux space."},
                {"step": "Quick Sort", "state": "Partition <pivot | pivot | >pivot", "note": "O(n log n) avg, O(n²) worst if bad pivot, O(log n) stack."},
            ],
            optimal={"code": "def merge_sort(arr):\n    if len(arr) <= 1: return arr\n    mid = len(arr) // 2\n    l, r = merge_sort(arr[:mid]), merge_sort(arr[mid:])\n    out = []; i = j = 0\n    while i < len(l) and j < len(r):\n        if l[i] <= r[j]: out.append(l[i]); i += 1\n        else: out.append(r[j]); j += 1\n    return out + l[i:] + r[j:]", "time": "O(n log n)", "space": "O(n)"},
            key_insight="Merge Sort excels on linked lists (O(1) merge links!) and inversion counting. Randomized Quickselect finds Kth largest in O(n) avg.",
            assessment_items=[
                {"id": "dsa-m04-t04-q1", "type": "concept", "prompt": "Which sort guarantees O(n log n) worst case AND stability?", "options": ["Quick sort", "Heap sort", "Merge sort", "Selection sort"], "answer_index": 2, "explanation": "Merge sort is both stable and strictly O(n log n) in all cases."}
            ],
        ),
        dsa_unit(
            title="Counting sort and heap sort",
            summary="Break the O(n log n) comparison barrier with Counting Sort `O(n + k)` on bounded integer ranges, and achieve O(1)-space worst-case `O(n log n)` with Heap Sort.",
            intuition="Counting sort doesn't compare elements — it tallies bucket counts directly!",
            dry_run_steps=[
                {"step": "nums=[2,0,2,1,0]", "state": "counts=[2,1,2]", "note": "Value = bucket index."},
                {"step": "Emit", "state": "[0,0,1,2,2]", "note": "O(n + k) linear when k is small!"},
            ],
            optimal={"code": "def counting_sort(nums, max_val):\n    count = [0] * (max_val + 1)\n    for x in nums: count[x] += 1\n    out = []\n    for val, c in enumerate(count):\n        out.extend([val] * c)\n    return out", "time": "O(n + k)", "space": "O(k)"},
            key_insight="Comparison sorts cannot beat Ω(n log n); counting/radix sorts exploit integer structure to hit linear time.",
            assessment_items=[
                {"id": "dsa-m04-t05-q1", "type": "concept", "prompt": "When is Counting Sort impractical?", "options": ["When range `k` of values is huge (e.g. 0..10^9) relative to `n`.", "When duplicates exist.", "When `n = 1000`.", "Never."], "answer_index": 0, "explanation": "Space and time depend on `k`, blowing up when `k` is massive."}
            ],
        ),
        dsa_unit(
            title="Custom sorting and comparators",
            summary="Use Python `key=` tuple functions or `functools.cmp_to_key` for custom pairwise orderings.",
            intuition="For 'Largest Number' (`'9'` before `'34'` before `'30'`), comparing `a+b` vs `b+a` cleanly uses `cmp_to_key`.",
            dry_run_steps=[{"step": "Compare '3' vs '30'", "state": "'330' > '303' -> '3' first", "note": "Pairwise comparison defines total order."}],
            optimal={"code": "from functools import cmp_to_key\ndef largest_num(nums):\n    strs = list(map(str, nums))\n    strs.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))\n    res = ''.join(strs)\n    return '0' if res[0] == '0' else res", "time": "O(n log n * L)", "space": "O(n * L)"},
            key_insight="Always test the all-zeros edge case (`[0, 0] -> '0'`, not `'00'`).",
            assessment_items=[
                {"id": "dsa-m04-t06-q1", "type": "output", "prompt": "In `cmp_to_key(cmp)`, returning `-1` means:", "options": ["`a` comes BEFORE `b`", "`a` comes AFTER `b`", "Equal", "Reverse entire list"], "answer_index": 0, "explanation": "Negative = `a < b` (first argument placed earlier)."}
            ],
        ),
    ],
    "dsa-m05-linked-lists": [
        dsa_unit(
            title="Singly, doubly and circular linked lists",
            summary="Understand node-and-pointer layouts offering O(1) insert/remove given a node reference, at the cost of O(n) random access.",
            intuition="A treasure hunt where each clue points to the next location — no jumping directly to clue #50!",
            dry_run_steps=[{"step": "Node", "state": "val | next -> Node -> None", "note": "Doubly adds prev pointer (powers LRU Cache!)."}],
            key_insight="Use a **dummy sentinel head** node (`dummy = Node(0, head)`) to wipe out edge cases when modifying the head.",
            assessment_items=[
                {"id": "dsa-m05-t01-q1", "type": "concept", "prompt": "Time complexity to access the k-th element in a singly linked list?", "options": ["O(1)", "O(log k)", "O(k)", "O(k²)"], "answer_index": 2, "explanation": "Must traverse pointers sequentially from head."}
            ],
            requires_coding_evidence=False,
        ),
        dsa_unit(
            title="Reversal",
            summary="Reverse a singly linked list cleanly in O(n) time and O(1) space using `prev, cur, nxt`.",
            intuition="Flip each arrow to point backward — save `nxt = cur.next` BEFORE overwriting `cur.next` so you don't drop the rest of the list!",
            dry_run_steps=[
                {"step": "Init", "state": "prev=None, cur=1->2->3", "note": "Save nxt=2."},
                {"step": "Flip", "state": "1->None, prev=1, cur=2->3", "note": "Advance both pointers."},
                {"step": "Done", "state": "prev=3->2->1->None", "note": "Return `prev`!"},
            ],
            optimal={"code": "def reverse_list(head):\n    prev, cur = None, head\n    while cur:\n        nxt = cur.next\n        cur.next = prev\n        prev = cur\n        cur = nxt\n    return prev", "time": "O(n)", "space": "O(1)"},
            key_insight="Always follow the 4-line dance: `save nxt -> flip next -> advance prev -> advance cur`.",
            edge_cases=["Empty list (`head is None`)", "Single node"],
            linked_problem_slugs=["reverse-linked-list"],
            assessment_items=[
                {"id": "dsa-m05-t02-q1", "type": "concept", "prompt": "Why save `nxt = cur.next` before `cur.next = prev`?", "options": ["Overwriting `cur.next` loses the reference to the remaining nodes.", "Speeds up Python GC.", "Avoids recursion.", "Optional in Python."], "answer_index": 0, "explanation": "Without `nxt`, the rest of the list becomes unreachable."}
            ],
        ),
        dsa_unit(
            title="Fast and slow pointers",
            summary="Find the middle node or nth-from-end in **one single pass** without counting length first.",
            intuition="When a runner runs twice as fast as a walker, the walker reaches the halfway mark right when the runner hits the finish line.",
            dry_run_steps=[
                {"step": "1->2->3->4->5", "state": "slow=1, fast=1 -> (2,3) -> (3,5)", "note": "fast.next is None -> slow=3 (middle)!"},
            ],
            optimal={"code": "def middle_node(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n    return slow", "time": "O(n)", "space": "O(1)"},
            key_insight="Check `while fast and fast.next:` to guard against `AttributeError` on `fast.next.next`.",
            assessment_items=[
                {"id": "dsa-m05-t03-q1", "type": "concept", "prompt": "Which loop guard safely prevents `AttributeError` when advancing `fast = fast.next.next`?", "options": ["while fast:", "while fast and fast.next:", "while slow:", "while fast.next:"], "answer_index": 1, "explanation": "Both `fast` and `fast.next` must be non-None."}
            ],
        ),
        dsa_unit(
            title="Cycle detection",
            summary="Detect cycles in O(1) space using Floyd's Tortoise and Hare algorithm — and find the exact cycle entry node.",
            intuition="On a circular track, a faster runner is mathematically guaranteed to lap and meet the slower runner.",
            dry_run_steps=[
                {"step": "Phase 1: Meet?", "state": "slow += 1, fast += 2", "note": "If fast hits None -> no cycle."},
                {"step": "Phase 2: Entry", "state": "Reset ptr to head; advance both += 1", "note": "Meet point = exact cycle start!"},
            ],
            optimal={"code": "def has_cycle(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n        if slow is fast:\n            return True\n    return False", "time": "O(n)", "space": "O(1)"},
            key_insight="Compare node identity with `is`, NOT node values (`==`).",
            linked_problem_slugs=["linked-list-cycle"],
            assessment_items=[
                {"id": "dsa-m05-t04-q1", "type": "concept", "prompt": "Space complexity of Floyd's cycle detection?", "options": ["O(n)", "O(1)", "O(log n)", "O(n²)"], "answer_index": 1, "explanation": "Uses only two pointers (unlike a visited `set` which uses O(n))."}
            ],
        ),
        dsa_unit(
            title="Merging linked lists",
            summary="Merge two sorted lists in O(1) extra space using a dummy sentinel node.",
            intuition="Compare the front heads of both lists, splice the smaller node onto `tail.next`, and attach whichever remainder is left.",
            dry_run_steps=[{"step": "Merge [1,4] & [2,3]", "state": "dummy -> 1 -> 2 -> 3 -> 4", "note": "Return `dummy.next`."}],
            optimal={"code": "def merge_two(l1, l2):\n    dummy = tail = ListNode(0)\n    while l1 and l2:\n        if l1.val <= l2.val:\n            tail.next, l1 = l1, l1.next\n        else:\n            tail.next, l2 = l2, l2.next\n        tail = tail.next\n    tail.next = l1 or l2\n    return dummy.next", "time": "O(n + m)", "space": "O(1)"},
            key_insight="Generalize to K sorted lists using a min-heap (`heapq`) in O(N log k)!",
            assessment_items=[
                {"id": "dsa-m05-t05-q1", "type": "concept", "prompt": "Why use a `dummy` node when building a merged linked list?", "options": ["Avoids special-case logic for initializing the head node.", "Sorts values faster.", "Reduces time complexity.", "Mandatory in Python."], "answer_index": 0, "explanation": "Every node simply attaches to `tail.next`, then return `dummy.next`."}
            ],
        ),
    ],
    "dsa-m06-stacks-queues": [
        dsa_unit(
            title="Stack, queue, circular queue and deque",
            summary="Use Python `list` for LIFO stacks and `collections.deque` for O(1) FIFO queues and double-ended sliding windows.",
            intuition="Stack = stack of plates (LIFO); Queue = ticket line (FIFO); Deque = line allowing O(1) access at both front and back.",
            dry_run_steps=[{"step": "Stack vs Queue", "state": "Stack: push/pop end | Queue: append right, popleft", "note": "Never use `list.pop(0)`!"}],
            optimal={"code": "from collections import deque\nstack = []; stack.append(1); stack.pop()\nqueue = deque(); queue.append(1); queue.popleft()", "time": "O(1) per op", "space": "O(n)"},
            key_insight="Use a matching-bracket stack for Valid Parentheses; `deque` for BFS.",
            linked_problem_slugs=["valid-parentheses"],
            assessment_items=[
                {"id": "dsa-m06-t01-q1", "type": "concept", "prompt": "Best built-in Python structure for a FIFO queue?", "options": ["list with pop(0)", "collections.deque with popleft()", "set", "tuple"], "answer_index": 1, "explanation": "`deque.popleft()` is O(1); `list.pop(0)` is O(n)."}
            ],
        ),
        dsa_unit(
            title="Monotonic stack and monotonic queue",
            summary="Keep elements strictly increasing/decreasing on a stack/deque to answer Next Greater Element and Sliding Window Maximum in O(n)!",
            intuition="If a taller building appears to your right, any shorter building behind it on the waiting stack is resolved right now and never needs checking again.",
            dry_run_steps=[
                {"step": "nums=[2, 1, 5, 3]", "state": "push idx 0 (2), push idx 1 (1)", "note": "Decreasing stack."},
                {"step": "See 5 (>1, >2)", "state": "pop 1 -> nge=5; pop 0 -> nge=5; push 2", "note": "Each index pushed & popped once!"},
                {"step": "Result", "state": "[5, 5, -1, -1]", "note": "Amortized O(n)!"},
            ],
            optimal={"code": "def next_greater(nums):\n    res = [-1] * len(nums)\n    st = []  # indices with decreasing values\n    for i, x in enumerate(nums):\n        while st and nums[st[-1]] < x:\n            res[st.pop()] = x\n        st.append(i)\n    return res", "time": "O(n)", "space": "O(n)"},
            key_insight="Whenever a problem asks for 'next greater/smaller', 'daily temperatures', or 'largest rectangle in histogram', immediately test a monotonic stack.",
            linked_problem_slugs=["daily-temperatures"],
            assessment_items=[
                {"id": "dsa-m06-t02-q1", "type": "concept", "prompt": "Why is the monotonic stack algorithm O(n) despite having a `while` inside a `for` loop?", "options": ["Each element is pushed once and popped at most once.", "The while loop always runs once.", "Python caches it.", "It is actually O(n²)."], "answer_index": 0, "explanation": "At most `n` pushes + `n` pops = `O(n)` total work."}
            ],
        ),
        dsa_unit(
            title="Expression evaluation",
            summary="Evaluate Reverse Polish Notation (RPN) with a stack in one pass and handle integer truncation toward zero.",
            intuition="Push numbers; on an operator, pop `b` (right) then `a` (left) and push `op(a, b)`.",
            dry_run_steps=[{"step": "['2', '1', '+', '3', '*']", "state": "push 2,1 -> '+' -> 3 -> push 3 -> '*' -> 9", "note": "Watch operand order `a - b` and `a / b`!"}],
            optimal={"code": "def eval_rpn(tokens):\n    st = []\n    for tok in tokens:\n        if tok in '+-*/':\n            b, a = st.pop(), st.pop()\n            if tok == '+': st.append(a + b)\n            elif tok == '-': st.append(a - b)\n            elif tok == '*': st.append(a * b)\n            else: st.append(int(a / b))  # truncate toward 0!\n        else:\n            st.append(int(tok))\n    return st[0]", "time": "O(n)", "space": "O(n)"},
            key_insight="Use `int(a / b)` (NOT `a // b`!) when problems specify truncation toward zero for negative results.",
            assessment_items=[
                {"id": "dsa-m06-t03-q1", "type": "output", "prompt": "Which Python expression truncates `-3 / 2` toward zero (`-1`)?", "options": ["-3 // 2", "int(-3 / 2)", "-3 % 2", "math.floor(-3 / 2)"], "answer_index": 1, "explanation": "`-3 // 2` floors to `-2`; `int(-3 / 2)` truncates to `-1`."}
            ],
        ),
        dsa_unit(
            title="Next greater/smaller element problems",
            summary="Apply monotonic stack variants for circular arrays (`range(2 * n)` with `% n`) and previous/next boundaries.",
            intuition="Looping `2 * n` indices wraps around cleanly to resolve circular next-greater queries.",
            dry_run_steps=[{"step": "Circular [1, 2, 1]", "state": "Loop i=0..5 using i % n", "note": "Output: [2, -1, 2]."}],
            optimal={"code": "def next_greater_circular(nums):\n    n = len(nums)\n    res = [-1] * n\n    st = []\n    for i in range(2 * n):\n        while st and nums[st[-1]] < nums[i % n]:\n            res[st.pop()] = nums[i % n]\n        if i < n:\n            st.append(i)\n    return res", "time": "O(n)", "space": "O(n)"},
            key_insight="Only push indices during the first pass (`if i < n:`) — the second pass only resolves remaining waiters.",
            assessment_items=[
                {"id": "dsa-m06-t04-q1", "type": "concept", "prompt": "In circular Next Greater Element, why loop `range(2 * n)`?", "options": ["So elements near the end can see wrapped elements at the front.", "To double the output array.", "To handle negative numbers.", "To avoid modulo."], "answer_index": 0, "explanation": "Wrapping once lets every element inspect all candidates after it cyclically."}
            ],
        ),
    ],
}
