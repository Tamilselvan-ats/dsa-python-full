import { useEffect, useState } from "react";
import { api } from "../api/client";
import type { CareerItem, MasteryStatus } from "../types";
import { ErrorBanner, LoadingState, MasteryBadge } from "../components/UI";

const STATUS_OPTIONS: MasteryStatus[] = [
  "NOT_STARTED",
  "IN_PROGRESS",
  "PRACTICING",
  "NEEDS_REVISION",
  "MASTERED",
];

export function CareerPrepPage() {
  const [items, setItems] = useState<CareerItem[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const load = () => {
    setLoading(true);
    setError(null);
    api
      .career()
      .then(setItems)
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(load, []);

  const handleStatusChange = async (slug: string, status: string) => {
    try {
      const updated = await api.updateCareer(slug, { status });
      setItems((prev) => prev.map((it) => (it.slug === slug ? updated : it)));
    } catch (err) {
      setError((err as Error).message);
    }
  };

  if (loading) return <LoadingState label="Loading career preparation roadmap..." />;
  if (error) return <ErrorBanner message={error} onRetry={load} />;

  const tracks = items.filter((i) => i.item_type === "track");
  const mocks = items.filter((i) => i.item_type === "mock_round");

  return (
    <div className="space-y-8">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Product-Company SWE Readiness
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">Career Preparation</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Companion tracks supporting your core Python and DSA study — covering CS fundamentals,
          OOD/LLD, system design, behavioural stories, and mock interview rounds.
        </p>
      </div>

      <section className="space-y-3">
        <h2 className="text-sm font-semibold uppercase tracking-wider text-[#9ca3af]">
          Core Career Tracks ({tracks.length})
        </h2>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {tracks.map((tr) => (
            <div key={tr.slug} className="card-surface flex flex-col justify-between p-5">
              <div>
                <div className="flex items-center justify-between gap-2">
                  <span className="font-mono text-xs text-[#facc15]">
                    Track {String(tr.order_index).padStart(2, "0")}
                  </span>
                  <MasteryBadge status={tr.status} />
                </div>
                <h3 className="mt-2.5 text-sm font-semibold text-[#f4f4f6]">{tr.title}</h3>
                <p className="mt-1 text-xs leading-relaxed text-[#9ca3af]">{tr.summary}</p>
                <ul className="mt-3 space-y-1 text-[11px] text-[#9ca3af]">
                  {tr.subtopics.map((s) => (
                    <li key={s} className="flex items-start gap-2">
                      <span className="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-[#facc15]" />
                      <span>{s}</span>
                    </li>
                  ))}
                </ul>
              </div>
              <div className="mt-4 border-t border-[#22222c] pt-3">
                <select
                  aria-label={`Status for ${tr.title}`}
                  value={tr.status}
                  onChange={(e) => handleStatusChange(tr.slug, e.target.value)}
                  className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
                >
                  {STATUS_OPTIONS.map((s) => (
                    <option key={s} value={s}>
                      {s.replace("_", " ")}
                    </option>
                  ))}
                </select>
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="space-y-3">
        <h2 className="text-sm font-semibold uppercase tracking-wider text-[#9ca3af]">
          Mock Interview Rounds ({mocks.length})
        </h2>
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {mocks.map((m) => (
            <div key={m.slug} className="card-surface p-5">
              <div className="flex items-center justify-between">
                <h3 className="text-sm font-semibold text-[#f4f4f6]">{m.title}</h3>
                <MasteryBadge status={m.status} />
              </div>
              <p className="mt-1.5 text-xs leading-relaxed text-[#9ca3af]">{m.summary}</p>
              <ul className="mt-3 space-y-1 text-[11px] text-[#9ca3af]">
                {m.subtopics.map((s) => (
                  <li key={s}>• {s}</li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
