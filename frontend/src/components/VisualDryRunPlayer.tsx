import { useState } from "react";
import { ChevronLeft, ChevronRight, RotateCcw, Sparkles } from "lucide-react";
import type { DryRunStep } from "../types";

export function VisualDryRunPlayer({ steps }: { steps: DryRunStep[] }) {
  const [idx, setIdx] = useState(0);
  if (!steps.length) return null;
  const current = steps[Math.min(idx, steps.length - 1)];

  return (
    <div className="card-surface space-y-4 p-5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-[#facc15]">
          <Sparkles className="h-3.5 w-3.5" /> Interactive Visual Dry Run
        </div>
        <span className="font-mono text-xs text-[#9ca3af]">
          Step {idx + 1} / {steps.length}
        </span>
      </div>

      <div className="rounded-xl border border-[#facc15]/30 bg-[#0d0d12] p-4 space-y-2">
        <div className="text-xs font-semibold text-[#facc15]">{current.step}</div>
        <div className="font-mono text-sm text-[#f4f4f6] break-words">{current.state}</div>
        <div className="text-xs text-[#9ca3af]">{current.note}</div>
      </div>

      <div className="flex items-center gap-1.5">
        {steps.map((_, i) => (
          <button
            key={i}
            aria-label={`Jump to step ${i + 1}`}
            onClick={() => setIdx(i)}
            className={`h-1.5 flex-1 rounded-full transition ${
              i === idx ? "bg-[#facc15]" : i < idx ? "bg-[#facc15]/40" : "bg-[#262631]"
            }`}
          />
        ))}
      </div>

      <div className="flex items-center justify-between gap-2">
        <button
          onClick={() => setIdx(0)}
          className="inline-flex items-center gap-1 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs text-[#9ca3af] hover:text-[#f4f4f6]"
        >
          <RotateCcw className="h-3.5 w-3.5" /> Reset
        </button>
        <div className="flex items-center gap-2">
          <button
            disabled={idx === 0}
            onClick={() => setIdx((v) => Math.max(0, v - 1))}
            className="inline-flex items-center gap-1 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs text-[#f4f4f6] hover:border-[#facc15]/40 disabled:opacity-40"
          >
            <ChevronLeft className="h-3.5 w-3.5" /> Prev
          </button>
          <button
            disabled={idx >= steps.length - 1}
            onClick={() => setIdx((v) => Math.min(steps.length - 1, v + 1))}
            className="inline-flex items-center gap-1 rounded-lg bg-[#facc15] px-3 py-1.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308] disabled:opacity-40"
          >
            Next <ChevronRight className="h-3.5 w-3.5" />
          </button>
        </div>
      </div>
    </div>
  );
}
