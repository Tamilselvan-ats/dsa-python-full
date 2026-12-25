import { useEffect, useState } from "react";
import { Download } from "lucide-react";
import { api } from "../api/client";
import type { RevisionData } from "../types";
import { EmptyState, ErrorBanner, LoadingState } from "../components/UI";

export function RevisionCentrePage() {
  const [data, setData] = useState<RevisionData | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    setError(null);
    api
      .revision()
      .then(setData)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, []);

  const handleRate = async (id: number, rating: number) => {
    try {
      await api.reviewRevisionItem(id, rating);
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleExport = async () => {
    const backup = await api.exportBackup();
    const blob = new Blob([JSON.stringify(backup, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `coding-academy-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!data) return <LoadingState label="Loading spaced revision queue..." />;

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Spaced Repetition Engine
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">Revision Centre</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            SM-2 inspired scheduling prioritizes repeated mistakes, low assessment scores, and
            overdue concepts. Back up your entire learning history anytime.
          </p>
        </div>

        <button
          onClick={handleExport}
          className="inline-flex items-center gap-2 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-4 py-2 text-xs font-semibold text-[#f4f4f6] hover:border-[#facc15]/40 hover:text-[#facc15]"
        >
          <Download className="h-3.5 w-3.5" /> Export Backup JSON
        </button>
      </div>

      <section className="space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="text-sm font-semibold text-[#f4f4f6]">
            Scheduled Queue ({data.queue.length})
          </h2>
          <span className="text-xs text-[#9ca3af]">{data.overdue_count} overdue</span>
        </div>

        {data.queue.length === 0 ? (
          <EmptyState
            title="No revision items due yet"
            description="Complete assessments or flag repeated mistakes to populate your spaced revision schedule automatically."
          />
        ) : (
          <div className="space-y-2.5">
            {data.queue.map((item) => (
              <div
                key={item.id}
                className="card-surface flex flex-col justify-between gap-3 p-4 sm:flex-row sm:items-center"
              >
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-medium text-[#f4f4f6]">{item.title}</span>
                    {item.is_overdue ? (
                      <span className="rounded-full bg-rose-500/15 px-2 py-0.5 text-[10px] font-medium text-rose-300">
                        Overdue
                      </span>
                    ) : null}
                  </div>
                  <div className="mt-0.5 text-xs text-[#9ca3af]">
                    Track: {item.track_slug} • Interval: {item.interval_days}d • Due:{" "}
                    {item.due_at.slice(0, 10)}
                  </div>
                </div>
                <div className="flex gap-1.5">
                  {[
                    { rating: 1, label: "Again" },
                    { rating: 2, label: "Hard" },
                    { rating: 3, label: "Good" },
                    { rating: 4, label: "Easy" },
                  ].map((btn) => (
                    <button
                      key={btn.rating}
                      onClick={() => handleRate(item.id, btn.rating)}
                      className="rounded-lg border border-[#2e2e3b] bg-[#1a1a22] px-2.5 py-1 text-xs text-[#d1d5db] hover:border-[#facc15]/50 hover:text-[#facc15]"
                    >
                      {btn.label}
                    </button>
                  ))}
                </div>
              </div>
            ))}
          </div>
        )}
      </section>

      <section className="space-y-3">
        <h2 className="text-sm font-semibold text-[#f4f4f6]">
          Recorded Mistakes ({data.mistakes.length})
        </h2>
        {data.mistakes.length === 0 ? (
          <EmptyState
            title="No mistakes recorded yet"
            description="When you hit bugs, failed edge cases, or conceptual misunderstandings, they are logged here for targeted revision."
          />
        ) : (
          <div className="space-y-2">
            {data.mistakes.map((m) => (
              <div key={m.id} className="card-surface p-4 text-xs">
                <div className="font-semibold text-[#f4f4f6]">{m.description}</div>
                <div className="mt-1 text-[#9ca3af]">Category: {m.category}</div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
