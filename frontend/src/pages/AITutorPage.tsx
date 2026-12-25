import { useEffect, useState } from "react";
import { Bot, CheckCircle2, Lock, XCircle } from "lucide-react";
import { api } from "../api/client";
import type { TutorStatus } from "../types";
import { ErrorBanner, LoadingState } from "../components/UI";

const MENTOR_MODES = [
  "Explain simpler",
  "Alternative explanation",
  "Line-by-line code walkthrough",
  "Debug my solution",
  "Identify logical flaws",
  "Progressive hint",
  "Generate extra practice",
  "Analyse approach",
  "Mock technical interview",
  "Complexity coaching",
  "Weak-topic revision plan",
  "Personalized quiz",
];

export function AITutorPage() {
  const [status, setStatus] = useState<TutorStatus | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    setError(null);
    api
      .tutorStatus()
      .then(setStatus)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, []);

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!status) return <LoadingState label="Checking server-side AI provider status..." />;

  return (
    <div className="space-y-6">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Optional Mentor Layer
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">AI Personal Tutor</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Strict, Socratic mentorship wired securely on the FastAPI backend. Full interactive chat
          and all 12 mentor modes activate in <strong>{status.interactive_chat_milestone}</strong>.
        </p>
      </div>

      <div className="card-surface p-5">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#facc15]/12 text-[#facc15]">
              <Bot className="h-5 w-5" />
            </div>
            <div>
              <div className="text-sm font-semibold text-[#f4f4f6]">
                Selected Provider:{" "}
                <span className="capitalize text-[#facc15]">{status.selected_provider}</span> (
                {status.selected_model})
              </div>
              <div className="text-xs text-[#9ca3af]">
                Strictness: <span className="capitalize">{status.mentor_strictness}</span> • Keys
                stored strictly in server environment variables
              </div>
            </div>
          </div>

          <span
            className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-medium ${
              status.available
                ? "border-emerald-500/30 bg-emerald-500/10 text-emerald-300"
                : "border-[#2e2e3b] bg-[#1a1a22] text-[#9ca3af]"
            }`}
          >
            {status.available ? (
              <>
                <CheckCircle2 className="h-3.5 w-3.5" /> Key Configured (Server-Side)
              </>
            ) : (
              <>
                <XCircle className="h-3.5 w-3.5" /> No Key Configured (Optional)
              </>
            )}
          </span>
        </div>

        <div className="mt-4 flex items-center gap-2 rounded-xl border border-[#262631] bg-[#16161d] px-3.5 py-2.5 text-xs text-[#9ca3af]">
          <Lock className="h-3.5 w-3.5 shrink-0 text-[#facc15]" />
          <span>
            API keys are never sent to the browser, stored in localStorage, or written into Git.
            AI responses never automatically mark any topic as <strong>MASTERED</strong>.
          </span>
        </div>
      </div>

      <div className="card-surface p-5">
        <h2 className="text-sm font-semibold text-[#f4f4f6]">
          Planned Mentor Modes (Milestone 6)
        </h2>
        <div className="mt-3 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
          {MENTOR_MODES.map((mode) => (
            <div
              key={mode}
              className="rounded-xl border border-[#262631] bg-[#16161d] px-3.5 py-2.5 text-xs text-[#d1d5db]"
            >
              {mode}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
