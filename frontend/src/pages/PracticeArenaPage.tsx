import { useEffect, useState } from "react";
import { api } from "../api/client";
import type { ProblemSummary } from "../types";
import { EmptyState, ErrorBanner, LoadingState } from "../components/UI";

const DIFF_STYLE: Record<string, string> = {
  easy: "bg-emerald-500/10 text-emerald-300 border-emerald-500/25",
  medium: "bg-amber-500/10 text-amber-300 border-amber-500/25",
  hard: "bg-rose-500/10 text-rose-300 border-rose-500/25",
};

export function PracticeArenaPage() {
  const [difficulty, setDifficulty] = useState("all");
  const [problems, setProblems] = useState<ProblemSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = (diff: string) => {
    setLoading(true);
    setError(null);
    api
      .problems(diff)
      .then(setProblems)
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    load(difficulty);
  }, [difficulty]);

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Problem Practice System
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">Practice Arena</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            Structured Easy, Medium, and Hard problems with constraints, progressive hints,
            test-case evaluation, complexity tracking, and personal notes.
          </p>
        </div>

        <div className="flex gap-1.5">
          {["all", "easy", "medium", "hard"].map((d) => (
            <button
              key={d}
              onClick={() => setDifficulty(d)}
              className={`rounded-lg border px-3 py-1.5 text-xs font-medium capitalize transition ${
                difficulty === d
                  ? "border-[#facc15] bg-[#facc15] text-[#0b0b0e]"
                  : "border-[#262631] bg-[#121217] text-[#9ca3af] hover:text-[#f4f4f6]"
              }`}
            >
              {d}
            </button>
          ))}
        </div>
      </div>

      {loading ? (
        <LoadingState label="Querying problem bank..." />
      ) : error ? (
        <ErrorBanner message={error} onRetry={() => load(difficulty)} />
      ) : problems.length === 0 ? (
        <EmptyState
          title="Problem bank populates in Milestone 3 & 4"
          description="The SQLite problems and submissions schema is live and connected. Original Python & DSA interview problems, hidden test cases, progressive hints, and verified external references are authored in Milestones 3–4."
        />
      ) : (
        <div className="card-surface overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-[#22222c] text-[#9ca3af]">
              <tr>
                <th className="px-4 py-3 font-medium">Status</th>
                <th className="px-4 py-3 font-medium">Title</th>
                <th className="px-4 py-3 font-medium">Difficulty</th>
                <th className="px-4 py-3 font-medium">Patterns</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#1e1e27]">
              {problems.map((p) => (
                <tr key={p.slug} className="hover:bg-[#16161d]">
                  <td className="px-4 py-3 text-[#9ca3af]">
                    {p.solved ? "Solved" : p.attempted ? "Attempted" : "—"}
                  </td>
                  <td className="px-4 py-3 font-medium text-[#f4f4f6]">{p.title}</td>
                  <td className="px-4 py-3">
                    <span
                      className={`inline-flex rounded-full border px-2.5 py-0.5 capitalize ${
                        DIFF_STYLE[p.difficulty] ?? ""
                      }`}
                    >
                      {p.difficulty}
                    </span>
                  </td>
                  <td className="px-4 py-3 text-[#9ca3af]">
                    {p.pattern_tags.join(", ") || "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
