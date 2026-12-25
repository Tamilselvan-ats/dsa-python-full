import { useEffect, useState } from "react";
import { CheckCircle2, Circle, Download, Plus, Trash2 } from "lucide-react";
import { api } from "../api/client";
import type { RevisionData } from "../types";
import { EmptyState, ErrorBanner, LoadingState } from "../components/UI";

export function RevisionCentrePage() {
  const [data, setData] = useState<RevisionData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  // Manual revision form
  const [revTitle, setRevTitle] = useState("");
  const [revTrack, setRevTrack] = useState<"python" | "dsa" | "career">("python");
  const [revDueDays, setRevDueDays] = useState(0);

  // Manual mistake form
  const [mistakeCategory, setMistakeCategory] = useState("logic");
  const [mistakeDesc, setMistakeDesc] = useState("");
  const [mistakeFix, setMistakeFix] = useState("");

  const load = () => {
    setError(null);
    api
      .revision()
      .then(setData)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, []);

  const flash = (msg: string) => {
    setNotice(msg);
    setTimeout(() => setNotice(null), 2500);
  };

  const handleRate = async (id: number, rating: number) => {
    try {
      await api.reviewRevisionItem(id, rating);
      flash("Rescheduled via SM-2 spaced repetition.");
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleDeleteRev = async (id: number) => {
    try {
      await api.deleteRevisionItem(id);
      flash("Removed revision item.");
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleAddManual = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!revTitle.trim()) return;
    try {
      await api.createManualRevision({
        title: revTitle.trim(),
        track_slug: revTrack,
        due_in_days: revDueDays,
        priority_boost: 2,
      });
      setRevTitle("");
      setRevDueDays(0);
      flash("Added manual revision item.");
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleAddMistake = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!mistakeDesc.trim()) return;
    try {
      await api.createMistake({
        category: mistakeCategory,
        description: mistakeDesc.trim(),
        fix_note: mistakeFix.trim() || undefined,
      });
      setMistakeDesc("");
      setMistakeFix("");
      flash("Mistake logged for revision.");
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleToggleMistake = async (id: number, currentlyResolved: boolean) => {
    try {
      await api.updateMistake(id, { resolved: !currentlyResolved });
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

  if (error && !data) return <ErrorBanner message={error} onRetry={load} />;
  if (!data) return <LoadingState label="Loading spaced revision queue..." />;

  const overdueItems = data.queue.filter((i) => i.is_overdue);
  const upcomingItems = data.queue.filter((i) => !i.is_overdue);
  const unresolvedCount = data.mistakes.filter((m) => !m.resolved).length;

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Spaced Repetition Engine
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">Revision Centre</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            SM-2 scheduling prioritizes repeated mistakes, failed assessments, and overdue items.
            Schedule manual revisions and track error patterns until resolved.
          </p>
        </div>

        <button
          onClick={handleExport}
          className="inline-flex items-center gap-2 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-4 py-2 text-xs font-semibold text-[#f4f4f6] hover:border-[#facc15]/40 hover:text-[#facc15]"
        >
          <Download className="h-3.5 w-3.5" /> Export Backup JSON
        </button>
      </div>

      {error ? <ErrorBanner message={error} /> : null}
      {notice ? (
        <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-2.5 text-xs font-medium text-emerald-300">
          {notice}
        </div>
      ) : null}

      {/* Quick-add forms */}
      <div className="grid gap-4 lg:grid-cols-2">
        <form onSubmit={handleAddManual} className="card-surface space-y-3 p-5">
          <h2 className="flex items-center gap-2 text-sm font-semibold text-[#f4f4f6]">
            <Plus className="h-4 w-4 text-[#facc15]" /> Schedule Manual Revision
          </h2>
          <input
            type="text"
            value={revTitle}
            onChange={(e) => setRevTitle(e.target.value)}
            placeholder="e.g. Python deepcopy vs shallow copy / Dijkstra stale heap check"
            className="w-full rounded-lg border border-[#2e2e3b] bg-[#0d0d12] px-3 py-2 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
          />
          <div className="flex flex-wrap items-center gap-2">
            <select
              value={revTrack}
              onChange={(e) => setRevTrack(e.target.value as "python" | "dsa" | "career")}
              className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs text-[#f4f4f6]"
            >
              <option value="python">Python</option>
              <option value="dsa">DSA</option>
              <option value="career">Career</option>
            </select>
            <select
              value={revDueDays}
              onChange={(e) => setRevDueDays(Number(e.target.value))}
              className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs text-[#f4f4f6]"
            >
              <option value={0}>Due today</option>
              <option value={1}>In 1 day</option>
              <option value={3}>In 3 days</option>
              <option value={7}>In 7 days</option>
            </select>
            <button
              type="submit"
              className="ml-auto rounded-lg bg-[#facc15] px-3.5 py-1.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
            >
              Add to Queue
            </button>
          </div>
        </form>

        <form onSubmit={handleAddMistake} className="card-surface space-y-3 p-5">
          <h2 className="flex items-center gap-2 text-sm font-semibold text-[#f4f4f6]">
            <Plus className="h-4 w-4 text-rose-400" /> Log Mistake Manually
          </h2>
          <input
            type="text"
            value={mistakeDesc}
            onChange={(e) => setMistakeDesc(e.target.value)}
            placeholder="What went wrong? (e.g. Forgot seen[0]=1 in prefix sum)"
            className="w-full rounded-lg border border-[#2e2e3b] bg-[#0d0d12] px-3 py-2 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
          />
          <div className="flex flex-wrap items-center gap-2">
            <select
              value={mistakeCategory}
              onChange={(e) => setMistakeCategory(e.target.value)}
              className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs text-[#f4f4f6]"
            >
              <option value="logic">logic</option>
              <option value="edge-case">edge-case</option>
              <option value="complexity">complexity</option>
              <option value="syntax">syntax</option>
              <option value="concept">concept</option>
            </select>
            <input
              type="text"
              value={mistakeFix}
              onChange={(e) => setMistakeFix(e.target.value)}
              placeholder="Takeaway / fix note (optional)"
              className="flex-1 rounded-lg border border-[#2e2e3b] bg-[#0d0d12] px-3 py-1.5 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
            />
            <button
              type="submit"
              className="rounded-lg border border-rose-500/40 bg-rose-500/15 px-3.5 py-1.5 text-xs font-semibold text-rose-200 hover:bg-rose-500/25"
            >
              Log Mistake
            </button>
          </div>
        </form>
      </div>

      {/* Overdue / Due Today */}
      <section className="space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="text-sm font-semibold text-[#f4f4f6]">
            Due Now / Overdue ({overdueItems.length})
          </h2>
          <span className="text-xs text-[#9ca3af]">
            Upcoming later: {upcomingItems.length}
          </span>
        </div>

        {overdueItems.length === 0 && upcomingItems.length === 0 ? (
          <EmptyState
            title="Revision queue is clear"
            description="Complete assessments, submit problems, or schedule a manual revision item above."
          />
        ) : (
          <div className="space-y-2.5">
            {data.queue.map((item) => (
              <div
                key={item.id}
                className="card-surface flex flex-col justify-between gap-3 p-4 sm:flex-row sm:items-center"
              >
                <div className="min-w-0">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="truncate font-medium text-[#f4f4f6]">{item.title}</span>
                    {item.is_overdue ? (
                      <span className="rounded-full bg-rose-500/15 px-2 py-0.5 text-[10px] font-medium text-rose-300">
                        Due / Overdue
                      </span>
                    ) : null}
                    {item.priority_boost > 0 ? (
                      <span className="rounded-full bg-amber-500/15 px-2 py-0.5 text-[10px] font-medium text-amber-300">
                        Priority +{item.priority_boost}
                      </span>
                    ) : null}
                  </div>
                  <div className="mt-0.5 text-xs text-[#9ca3af]">
                    Track: {item.track_slug} • Interval: {item.interval_days}d • Ease:{" "}
                    {item.ease_factor.toFixed(2)} • Due: {item.due_at.slice(0, 10)}
                  </div>
                </div>
                <div className="flex flex-wrap items-center gap-1.5">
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
                  <button
                    aria-label={`Remove ${item.title}`}
                    onClick={() => handleDeleteRev(item.id)}
                    className="rounded-lg border border-[#2e2e3b] p-1.5 text-[#6b7280] hover:border-rose-500/40 hover:text-rose-300"
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Mistakes Log */}
      <section className="space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="text-sm font-semibold text-[#f4f4f6]">
            Mistake Log ({data.mistakes.length})
          </h2>
          <span className="text-xs text-[#9ca3af]">{unresolvedCount} unresolved</span>
        </div>

        {data.mistakes.length === 0 ? (
          <EmptyState
            title="No mistakes recorded yet"
            description="Failed assessments, failed coding tests, and manual error notes appear here so you never repeat the same mistake twice."
          />
        ) : (
          <div className="space-y-2">
            {data.mistakes.map((m) => (
              <div
                key={m.id}
                className={`card-surface flex items-start justify-between gap-3 p-4 text-xs ${
                  m.resolved ? "opacity-60" : ""
                }`}
              >
                <div className="flex items-start gap-3">
                  <button
                    onClick={() => handleToggleMistake(m.id, m.resolved)}
                    className="mt-0.5 text-[#facc15]"
                    aria-label={m.resolved ? "Reopen mistake" : "Mark resolved"}
                  >
                    {m.resolved ? (
                      <CheckCircle2 className="h-4 w-4 text-emerald-400" />
                    ) : (
                      <Circle className="h-4 w-4 text-[#6b7280] hover:text-[#facc15]" />
                    )}
                  </button>
                  <div>
                    <div className="flex flex-wrap items-center gap-2">
                      <span
                        className={`font-semibold ${
                          m.resolved ? "line-through text-[#9ca3af]" : "text-[#f4f4f6]"
                        }`}
                      >
                        {m.description}
                      </span>
                      <span className="rounded bg-[#1e1e27] px-2 py-0.5 text-[10px] capitalize text-[#9ca3af]">
                        {m.category}
                      </span>
                    </div>
                    {m.fix_note ? (
                      <div className="mt-1 text-[#9ca3af]">Fix: {m.fix_note}</div>
                    ) : null}
                  </div>
                </div>
                <span className="shrink-0 text-[10px] text-[#6b7280]">
                  {m.created_at.slice(0, 10)}
                </span>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
