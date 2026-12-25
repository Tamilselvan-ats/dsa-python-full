import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, CheckSquare, FolderGit2, Square } from "lucide-react";
import { api } from "../api/client";
import type { ChecklistItem, MiniProject, ModuleSummary } from "../types";
import { ErrorBanner, LoadingState, MasteryBadge, ProgressBar } from "../components/UI";

type Tab = "chapters" | "projects" | "checklist";

export function PythonAcademyPage() {
  const [tab, setTab] = useState<Tab>("chapters");
  const [modules, setModules] = useState<ModuleSummary[]>([]);
  const [projects, setProjects] = useState<MiniProject[]>([]);
  const [checklist, setChecklist] = useState<ChecklistItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    setLoading(true);
    setError(null);
    Promise.all([api.trackModules("python"), api.miniProjects(), api.checklist()])
      .then(([mods, mps, chks]) => {
        setModules(mods);
        setProjects(mps);
        setChecklist(chks);
      })
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(load, []);

  const handleToggleChecklist = async (item: ChecklistItem) => {
    try {
      const updated = await api.toggleChecklist(item.slug, !item.checked);
      setChecklist((prev) => prev.map((c) => (c.slug === item.slug ? updated : c)));
    } catch (err) {
      setError((err as Error).message);
    }
  };

  if (loading) return <LoadingState label="Loading canonical 19-chapter Python curriculum..." />;
  if (error) return <ErrorBanner message={error} onRetry={load} />;

  const groupedChecklist = checklist.reduce<Record<string, ChecklistItem[]>>((acc, item) => {
    (acc[item.group_name] ||= []).push(item);
    return acc;
  }, {});

  const checkedCount = checklist.filter((c) => c.checked).length;

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Canonical Handbook Curriculum
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">Python Mastery Academy</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            All 19 chapters, standard-library reference modules, Chapter 19 mastery checklist, and
            6 mini-projects from <em>The Python Foundations &amp; Language Mastery Handbook</em>.
          </p>
        </div>

        <div className="inline-flex rounded-xl border border-[#262631] bg-[#121217] p-1">
          {[
            { id: "chapters" as Tab, label: `19 Chapters` },
            { id: "projects" as Tab, label: `6 Mini-Projects` },
            { id: "checklist" as Tab, label: `Checklist (${checkedCount}/${checklist.length})` },
          ].map((t) => (
            <button
              key={t.id}
              onClick={() => setTab(t.id)}
              className={`rounded-lg px-3 py-1.5 text-xs font-medium transition ${
                tab === t.id
                  ? "bg-[#facc15] text-[#0b0b0e]"
                  : "text-[#9ca3af] hover:text-[#f4f4f6]"
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>
      </div>

      {tab === "chapters" ? (
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {modules.map((m) => (
            <Link
              key={m.slug}
              to={`/modules/${m.slug}`}
              className="card-surface group flex flex-col justify-between p-5 transition hover:border-[#facc15]/40"
            >
              <div>
                <div className="flex items-center justify-between gap-2">
                  <span className="rounded bg-[#22222c] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#facc15]">
                    {m.code}
                  </span>
                  <span className="text-[11px] capitalize text-[#6b7280]">{m.level}</span>
                </div>
                <h2 className="mt-3 text-sm font-semibold text-[#f4f4f6] group-hover:text-[#facc15]">
                  {m.title}
                </h2>
                <p className="mt-1.5 text-xs leading-relaxed text-[#9ca3af]">{m.summary}</p>
              </div>
              <div className="mt-4 space-y-2 border-t border-[#22222c] pt-3">
                <div className="flex items-center justify-between text-[11px] text-[#9ca3af]">
                  <span>
                    {m.mastered_count}/{m.topic_count} mastered
                  </span>
                  <span className="text-[#6b7280]">
                    {m.content_ready ? "Interactive Ready" : "Queued: M2"}
                  </span>
                </div>
                <ProgressBar percent={m.progress_percent} />
                <div className="flex items-center justify-end text-xs font-medium text-[#facc15]">
                  Open chapter <ArrowRight className="ml-1 h-3 w-3" />
                </div>
              </div>
            </Link>
          ))}
        </div>
      ) : null}

      {tab === "projects" ? (
        <div className="grid gap-4 md:grid-cols-2">
          {projects.map((mp) => (
            <div key={mp.slug} className="card-surface flex flex-col justify-between p-5">
              <div>
                <div className="flex items-center justify-between">
                  <span className="flex items-center gap-1.5 font-mono text-xs text-[#facc15]">
                    <FolderGit2 className="h-3.5 w-3.5" /> Project {mp.order_index}
                  </span>
                  <MasteryBadge status={mp.status} />
                </div>
                <h2 className="mt-2.5 text-base font-semibold text-[#f4f4f6]">{mp.title}</h2>
                <p className="mt-1 text-xs leading-relaxed text-[#9ca3af]">{mp.summary}</p>
                <div className="mt-3 flex flex-wrap gap-1.5">
                  {mp.concepts_used.map((c) => (
                    <span
                      key={c}
                      className="rounded-md border border-[#2c2c38] bg-[#1a1a22] px-2 py-0.5 font-mono text-[11px] text-[#d1d5db]"
                    >
                      {c}
                    </span>
                  ))}
                </div>
                <ul className="mt-4 space-y-1.5 text-xs text-[#9ca3af]">
                  {mp.requirements.map((req) => (
                    <li key={req} className="flex items-start gap-2">
                      <span className="mt-1 h-1.5 w-1.5 shrink-0 rounded-full bg-[#facc15]" />
                      <span>{req}</span>
                    </li>
                  ))}
                </ul>
              </div>
              <div className="mt-4 border-t border-[#22222c] pt-3 text-[11px] text-[#6b7280]">
                {mp.content_ready
                  ? "Workspace ready"
                  : "Guided sandbox & starter tests activate in Milestone 2 & 4."}
              </div>
            </div>
          ))}
        </div>
      ) : null}

      {tab === "checklist" ? (
        <div className="space-y-4">
          {Object.entries(groupedChecklist).map(([group, items]) => (
            <div key={group} className="card-surface p-5">
              <div className="mb-3 flex items-center justify-between">
                <h2 className="text-sm font-semibold text-[#f4f4f6]">{group}</h2>
                <span className="text-xs text-[#9ca3af]">
                  {items.filter((i) => i.checked).length}/{items.length} self-checked
                </span>
              </div>
              <div className="space-y-2">
                {items.map((item) => (
                  <button
                    key={item.slug}
                    onClick={() => handleToggleChecklist(item)}
                    className="flex w-full items-start gap-3 rounded-xl border border-[#262631] bg-[#16161d] px-3.5 py-2.5 text-left text-xs transition hover:border-[#363646]"
                  >
                    {item.checked ? (
                      <CheckSquare className="mt-0.5 h-4 w-4 shrink-0 text-[#facc15]" />
                    ) : (
                      <Square className="mt-0.5 h-4 w-4 shrink-0 text-[#6b7280]" />
                    )}
                    <span className={item.checked ? "text-[#f4f4f6]" : "text-[#d1d5db]"}>
                      {item.label}
                    </span>
                  </button>
                ))}
              </div>
            </div>
          ))}
        </div>
      ) : null}
    </div>
  );
}
