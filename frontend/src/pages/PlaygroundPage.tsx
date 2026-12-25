import { useState } from "react";
import { useLocation } from "react-router-dom";
import { Clock, Play, RotateCcw, ShieldCheck, Terminal, Trash2 } from "lucide-react";
import { CodeEditor } from "../components/CodeEditor";
import { usePyodide, type RunResult } from "../hooks/usePyodide";

const PRESETS: Record<string, { label: string; code: string; stdin?: string }> = {
  scratch: {
    label: "Scratchpad",
    code: `# Isolated Browser Python (Pyodide Web Worker)
# Learner code NEVER executes on the FastAPI server!

def greet(name: str) -> str:
    return f"Hello, {name}! Ready for Google SWE prep."

print(greet("Coder"))
`,
  },
  collections: {
    label: "collections demo",
    code: `from collections import Counter, defaultdict, deque

word = "banana"
print("Counter:", Counter(word).most_common(2))

groups = defaultdict(list)
for w in ["eat", "tea", "tan", "ate"]:
    groups["".join(sorted(w))].append(w)
print("Groups:", list(groups.values()))

q = deque([1, 2, 3])
q.appendleft(0)
print("Pop left:", q.popleft(), "| Remaining:", list(q))
`,
  },
  stdin: {
    label: "Fast stdin parsing",
    stdin: "4\n10 25 30 5\n",
    code: `import sys

n = int(sys.stdin.readline().strip())
nums = list(map(int, sys.stdin.readline().split()))
print(f"Count={n}, Sum={sum(nums)}, Max={max(nums)}")
`,
  },
  binary_search: {
    label: "Binary search",
    code: `from bisect import bisect_left, bisect_right

arr = [10, 20, 20, 20, 40, 50]
print("bisect_left(20):", bisect_left(arr, 20))
print("bisect_right(20):", bisect_right(arr, 20))
print("count(20):", bisect_right(arr, 20) - bisect_left(arr, 20))
`,
  },
};

export function PlaygroundPage() {
  const location = useLocation();
  const state = (location.state as { code?: string; title?: string } | null) ?? null;

  const [presetKey, setPresetKey] = useState("scratch");
  const [code, setCode] = useState(state?.code ?? PRESETS.scratch.code);
  const [stdin, setStdin] = useState(PRESETS.scratch.stdin ?? "");
  const [result, setResult] = useState<RunResult | null>(null);
  const { status, statusMsg, runCode, resetRuntime } = usePyodide();

  const applyPreset = (key: string) => {
    setPresetKey(key);
    setCode(PRESETS[key].code);
    setStdin(PRESETS[key].stdin ?? "");
    setResult(null);
  };

  const handleRun = async () => {
    const res = await runCode(code, stdin);
    setResult(res);
  };

  const handleReset = () => {
    setCode(state?.code ?? PRESETS[presetKey].code);
    setResult(null);
  };

  return (
    <div className="space-y-5">
      <div className="flex flex-col justify-between gap-4 lg:flex-row lg:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Monaco Editor + Pyodide Web Worker
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">Coding Playground</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            Execute Python directly inside an isolated browser Web Worker with automatic timeout
            termination. Works completely independently of any AI API key.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2 text-xs">
          <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-3 py-1 text-emerald-300">
            <ShieldCheck className="h-3.5 w-3.5" /> {statusMsg}
          </span>
        </div>
      </div>

      {/* Presets & Toolbar */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap gap-1.5">
          {Object.entries(PRESETS).map(([k, p]) => (
            <button
              key={k}
              onClick={() => applyPreset(k)}
              className={`rounded-lg border px-3 py-1.5 text-xs font-medium transition ${
                presetKey === k
                  ? "border-[#facc15] bg-[#facc15]/15 text-[#facc15]"
                  : "border-[#262631] bg-[#121217] text-[#9ca3af] hover:text-[#f4f4f6]"
              }`}
            >
              {p.label}
            </button>
          ))}
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={handleReset}
            className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-xs font-medium text-[#d1d5db] hover:border-[#facc15]/40"
          >
            <RotateCcw className="h-3.5 w-3.5" /> Reset
          </button>
          <button
            onClick={() => {
              resetRuntime();
              setResult(null);
            }}
            className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-xs font-medium text-[#9ca3af] hover:text-rose-300"
          >
            <Trash2 className="h-3.5 w-3.5" /> Restart Worker
          </button>
          <button
            disabled={status === "running"}
            onClick={handleRun}
            className="inline-flex items-center gap-1.5 rounded-lg bg-[#facc15] px-4 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308] disabled:opacity-60"
          >
            <Play className="h-3.5 w-3.5" /> {status === "running" ? "Running..." : "Run Python"}
          </button>
        </div>
      </div>

      {/* Editor + IO split */}
      <div className="grid gap-4 lg:grid-cols-3">
        <div className="space-y-2 lg:col-span-2">
          <div className="flex items-center gap-2 text-xs text-[#9ca3af]">
            <Terminal className="h-3.5 w-3.5 text-[#facc15]" />
            <span className="font-mono">{state?.title ? `${state.title}` : "scratch.py"}</span>
          </div>
          <CodeEditor value={code} onChange={setCode} height="430px" />
        </div>

        <div className="flex flex-col gap-4">
          <div className="card-surface flex flex-col gap-2 p-4">
            <label className="text-[11px] font-semibold uppercase tracking-wider text-[#9ca3af]">
              Standard Input (stdin)
            </label>
            <textarea
              rows={4}
              value={stdin}
              onChange={(e) => setStdin(e.target.value)}
              placeholder="Optional input lines for input() or sys.stdin.readline()..."
              className="w-full rounded-lg border border-[#262631] bg-[#0d0d12] p-2.5 font-mono text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
            />
          </div>

          <div className="card-surface flex flex-1 flex-col gap-2 p-4">
            <div className="flex items-center justify-between text-[11px]">
              <span className="font-semibold uppercase tracking-wider text-[#9ca3af]">
                Output Console
              </span>
              {result ? (
                <span className="inline-flex items-center gap-1 font-mono text-[#facc15]">
                  <Clock className="h-3 w-3" /> {result.executionMs} ms
                </span>
              ) : null}
            </div>

            {!result ? (
              <div className="flex-1 rounded-lg border border-dashed border-[#262631] bg-[#0d0d12] p-3 font-mono text-xs text-[#6b7280]">
                Click &quot;Run Python&quot; to execute in an isolated browser Web Worker.
              </div>
            ) : (
              <div className="flex-1 space-y-2 overflow-auto rounded-lg border border-[#262631] bg-[#0d0d12] p-3 font-mono text-xs">
                {result.stdout ? (
                  <pre className="whitespace-pre-wrap text-emerald-200">{result.stdout}</pre>
                ) : null}
                {result.stderr ? (
                  <pre className="whitespace-pre-wrap text-amber-200">{result.stderr}</pre>
                ) : null}
                {result.error ? (
                  <pre className="whitespace-pre-wrap text-rose-300">{result.error}</pre>
                ) : null}
                {!result.stdout && !result.stderr && !result.error ? (
                  <span className="text-[#6b7280]">(No output printed — exit OK)</span>
                ) : null}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
