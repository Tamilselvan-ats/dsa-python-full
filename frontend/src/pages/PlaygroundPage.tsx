import { Terminal, ShieldCheck, Timer, Play } from "lucide-react";

export function PlaygroundPage() {
  return (
    <div className="space-y-6">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Isolated Browser Execution
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">Coding Playground</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Interactive Python environment powered by Monaco Editor and Pyodide running inside an
          isolated Web Worker — scheduled for <strong>Milestone 4</strong>.
        </p>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        {[
          {
            icon: ShieldCheck,
            title: "Web Worker Isolation",
            desc: "Student Python code executes in your browser only — never on the FastAPI server.",
          },
          {
            icon: Timer,
            title: "Timeout Guard",
            desc: "Automatic worker termination & recovery protects against accidental infinite loops.",
          },
          {
            icon: Play,
            title: "Zero AI Dependency",
            desc: "Starter code, stdin/stdout, test cases, and execution timing work offline of any LLM.",
          },
        ].map(({ icon: Icon, title, desc }) => (
          <div key={title} className="card-surface p-5">
            <Icon className="h-5 w-5 text-[#facc15]" />
            <h2 className="mt-3 text-sm font-semibold text-[#f4f4f6]">{title}</h2>
            <p className="mt-1 text-xs leading-relaxed text-[#9ca3af]">{desc}</p>
          </div>
        ))}
      </div>

      <div className="card-surface overflow-hidden">
        <div className="flex items-center justify-between border-b border-[#22222c] bg-[#14141b] px-4 py-2.5 text-xs text-[#9ca3af]">
          <span className="flex items-center gap-2 font-mono">
            <Terminal className="h-3.5 w-3.5 text-[#facc15]" /> scratch.py (Milestone 4 preview)
          </span>
          <span>Pyodide Worker: Not mounted yet</span>
        </div>
        <pre className="overflow-x-auto bg-[#0d0d12] p-5 font-mono text-xs leading-relaxed text-[#9ca3af]">
{`# Milestone 4 replaces this preview with a live Monaco Editor + Pyodide Web Worker.
# Planned features:
#   • Run / Reset / Custom stdin / Execution time (ms)
#   • Automated test-case runner with pass/fail diffs
#   • Solution comparison & error traceback viewer
#   • Timeout configured in Settings -> Pyodide Timeout`}
        </pre>
      </div>
    </div>
  );
}
