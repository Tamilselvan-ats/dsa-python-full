import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, Search } from "lucide-react";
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
  const [query, setQuery] = useState("");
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

  const filtered = problems.filter((p) => {
    const q = query.trim().toLowerCase();
    if (!q) return true;
    return (
      p.title.toLowerCase().includes(q) ||
      p.topic_tags.some((t) => t.toLowerCase().includes(q)) ||
      p.pattern_tags.some((t) => t.toLowerCase().includes(q))
    );
  });

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Problem Practice System
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">Practice Arena</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            Original Easy, Medium, and Hard Python interview problems with constraints, progressive
            hints, brute-force vs optimal comparisons, personal notes, and verified topic links.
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

      <div className="relative max-w-md">
        <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-[#6b7280]" />
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search by title, topic, or pattern (e.g. sliding-window, dp)..."
          className="w-full rounded-xl border border-[#262631] bg-[#121217] py-2 pl-9 pr-3 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
        />
      </div>

      {loading ? (
        <LoadingState label="Querying problem bank..." />
      ) : error ? (
        <ErrorBanner message={error} onRetry={() => load(difficulty)} />
      ) : filtered.length === 0 ? (
        <EmptyState
          title="No matching problems"
          description="Try clearing the search query or selecting 'all' difficulties."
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
                <th className="px-4 py-3 text-right font-medium">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#1e1e27]">
              {filtered.map((p) => (
                <tr key={p.slug} className="hover:bg-[#16161d]">
                  <td className="px-4 py-3 text-[#9ca3af]">
                    {p.solved ? (
                      <span className="font-medium text-emerald-300">Solved</span>
                    ) : p.attempted ? (
                      <span className="text-amber-300">Attempted</span>
                    ) : (
                      "—"
                    )}
                  </td>
                  <td className="px-4 py-3 font-semibold text-[#f4f4f6]">
                    <Link to={`/practice/${p.slug}`} className="hover:text-[#facc15]">
                      {p.title}
                    </Link>
                  </td>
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
                    {p.pattern_tags.join(", ") || p.topic_tags.join(", ") || "—"}
                  </td>
                  <td className="px-4 py-3 text-right">
                    <Link
                      to={`/practice/${p.slug}`}
                      className="inline-flex items-center gap-1 font-medium text-[#facc15] hover:underline"
                    >
                      Open <ArrowRight className="h-3 w-3" />
                    </Link>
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
