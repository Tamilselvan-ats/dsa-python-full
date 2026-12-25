import { useEffect, useState } from "react";
import { Pause, Play, RotateCcw, Save, Timer } from "lucide-react";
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

function formatTime(secs: number): string {
  const m = Math.floor(secs / 60);
  const s = secs % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export function CareerPrepPage() {
  const [items, setItems] = useState<CareerItem[]>([]);
  const [noteDrafts, setNoteDrafts] = useState<Record<string, string>>({});
  const [activeMockSlug, setActiveMockSlug] = useState<string | null>(null);
  const [secondsLeft, setSecondsLeft] = useState<number>(45 * 60);
  const [running, setRunning] = useState(false);
  const [savedMsg, setSavedMsg] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const load = () => {
    setLoading(true);
    setError(null);
    api
      .career()
      .then((rows) => {
        setItems(rows);
        const drafts: Record<string, string> = {};
        for (const r of rows) drafts[r.slug] = r.notes || "";
        setNoteDrafts(drafts);
        const firstMock = rows.find((r) => r.item_type === "mock_round");
        if (firstMock && !activeMockSlug) setActiveMockSlug(firstMock.slug);
      })
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(load, []);

  useEffect(() => {
    if (!running) return;
    const timer = window.setInterval(() => {
      setSecondsLeft((prev) => {
        if (prev <= 1) {
          setRunning(false);
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(timer);
  }, [running]);

  const flash = (msg: string) => {
    setSavedMsg(msg);
    setTimeout(() => setSavedMsg(null), 2500);
  };

  const handleStatusChange = async (slug: string, status: string) => {
    try {
      const updated = await api.updateCareer(slug, { status });
      setItems((prev) => prev.map((it) => (it.slug === slug ? updated : it)));
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleSaveNotes = async (slug: string) => {
    try {
      const updated = await api.updateCareer(slug, { notes: noteDrafts[slug] ?? "" });
      setItems((prev) => prev.map((it) => (it.slug === slug ? updated : it)));
      flash(`Saved notes for ${updated.title}.`);
    } catch (err) {
      setError((err as Error).message);
    }
  };

  if (loading) return <LoadingState label="Loading career preparation roadmap..." />;
  if (error) return <ErrorBanner message={error} onRetry={load} />;

  const tracks = items.filter((i) => i.item_type === "track");
  const mocks = items.filter((i) => i.item_type === "mock_round");
  const activeMock = mocks.find((m) => m.slug === activeMockSlug) ?? mocks[0];

  return (
    <div className="space-y-8">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Product-Company SWE Readiness
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">Career Preparation</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Companion tracks supporting your core Python and DSA mastery — CS fundamentals, OOD/LLD,
          system design, behavioural stories, and a timed Mock Interview workspace.
        </p>
      </div>

      {savedMsg ? (
        <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-2.5 text-xs font-medium text-emerald-300">
          {savedMsg}
        </div>
      ) : null}

      {/* Interactive Mock Interview Workspace */}
      {activeMock ? (
        <section className="card-surface space-y-4 border-[#facc15]/25 p-5">
          <div className="flex flex-col justify-between gap-4 lg:flex-row lg:items-center">
            <div>
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-[#facc15]">
                <Timer className="h-3.5 w-3.5" /> Interactive Mock Interview Workspace
              </div>
              <h2 className="mt-1 text-lg font-bold text-[#f4f4f6]">{activeMock.title}</h2>
              <p className="mt-0.5 text-xs text-[#9ca3af]">{activeMock.summary}</p>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <div className="rounded-xl border border-[#2e2e3b] bg-[#0d0d12] px-4 py-2 font-mono text-xl font-bold text-[#facc15]">
                {formatTime(secondsLeft)}
              </div>
              <button
                onClick={() => setRunning((r) => !r)}
                className="inline-flex items-center gap-1.5 rounded-lg bg-[#facc15] px-3.5 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
              >
                {running ? (
                  <>
                    <Pause className="h-3.5 w-3.5" /> Pause
                  </>
                ) : (
                  <>
                    <Play className="h-3.5 w-3.5" /> Start
                  </>
                )}
              </button>
              <button
                onClick={() => {
                  setRunning(false);
                  setSecondsLeft(45 * 60);
                }}
                className="inline-flex items-center gap-1 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-xs text-[#d1d5db]"
              >
                <RotateCcw className="h-3.5 w-3.5" /> 45m
              </button>
              <button
                onClick={() => {
                  setRunning(false);
                  setSecondsLeft(30 * 60);
                }}
                className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-xs text-[#d1d5db]"
              >
                30m
              </button>
            </div>
          </div>

          <div className="flex flex-wrap gap-1.5">
            {mocks.map((m) => (
              <button
                key={m.slug}
                onClick={() => setActiveMockSlug(m.slug)}
                className={`rounded-lg border px-3 py-1.5 text-xs font-medium transition ${
                  activeMock.slug === m.slug
                    ? "border-[#facc15] bg-[#facc15]/15 text-[#facc15]"
                    : "border-[#262631] bg-[#16161d] text-[#9ca3af] hover:text-[#f4f4f6]"
                }`}
              >
                {m.title}
              </button>
            ))}
          </div>

          <div className="grid gap-4 lg:grid-cols-2">
            <div className="rounded-xl border border-[#262631] bg-[#16161d] p-4">
              <div className="mb-2 text-xs font-semibold uppercase tracking-wider text-[#9ca3af]">
                Self-Evaluation Rubric
              </div>
              <ul className="space-y-2 text-xs text-[#d1d5db]">
                {activeMock.subtopics.map((s) => (
                  <li key={s} className="flex items-start gap-2">
                    <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-[#facc15]" />
                    <span>{s}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="space-y-2">
              <textarea
                rows={4}
                value={noteDrafts[activeMock.slug] ?? ""}
                onChange={(e) =>
                  setNoteDrafts({ ...noteDrafts, [activeMock.slug]: e.target.value })
                }
                placeholder="Mock debrief: strengths, gaps caught, time management, follow-up topics..."
                className="w-full rounded-xl border border-[#262631] bg-[#0d0d12] p-3 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
              />
              <div className="flex items-center justify-between gap-2">
                <select
                  aria-label={`Status for ${activeMock.title}`}
                  value={activeMock.status}
                  onChange={(e) => handleStatusChange(activeMock.slug, e.target.value)}
                  className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs text-[#f4f4f6]"
                >
                  {STATUS_OPTIONS.map((s) => (
                    <option key={s} value={s}>
                      {s.replace("_", " ")}
                    </option>
                  ))}
                </select>
                <button
                  onClick={() => handleSaveNotes(activeMock.slug)}
                  className="inline-flex items-center gap-1.5 rounded-lg bg-[#facc15] px-3 py-1.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                >
                  <Save className="h-3.5 w-3.5" /> Save Debrief
                </button>
              </div>
            </div>
          </div>
        </section>
      ) : null}

      {/* Core Career Tracks */}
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
              <div className="mt-4 space-y-2 border-t border-[#22222c] pt-3">
                <textarea
                  rows={2}
                  value={noteDrafts[tr.slug] ?? ""}
                  onChange={(e) => setNoteDrafts({ ...noteDrafts, [tr.slug]: e.target.value })}
                  placeholder="Personal roadmap notes..."
                  className="w-full rounded-lg border border-[#262631] bg-[#0d0d12] p-2 text-[11px] text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
                />
                <div className="flex items-center gap-2">
                  <select
                    aria-label={`Status for ${tr.title}`}
                    value={tr.status}
                    onChange={(e) => handleStatusChange(tr.slug, e.target.value)}
                    className="flex-1 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2 py-1.5 text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
                  >
                    {STATUS_OPTIONS.map((s) => (
                      <option key={s} value={s}>
                        {s.replace("_", " ")}
                      </option>
                    ))}
                  </select>
                  <button
                    onClick={() => handleSaveNotes(tr.slug)}
                    className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-xs font-medium text-[#facc15] hover:border-[#facc15]/40"
                    title="Save notes"
                  >
                    Save
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
