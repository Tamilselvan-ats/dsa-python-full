import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowRight,
  CheckCircle2,
  CheckSquare,
  ExternalLink,
  Eye,
  EyeOff,
  FolderGit2,
  Save,
  Square,
} from "lucide-react";
import { api } from "../api/client";
import type {
  ChecklistItem,
  MasteryStatus,
  MiniProject,
  ModuleSummary,
  PythonAppendix,
} from "../types";
import { ErrorBanner, LoadingState, MasteryBadge, ProgressBar } from "../components/UI";

type Tab = "chapters" | "projects" | "checklist" | "appendix";

const PROJECT_STATUSES: MasteryStatus[] = [
  "NOT_STARTED",
  "IN_PROGRESS",
  "PRACTICING",
  "MASTERED",
];

export function PythonAcademyPage() {
  const [tab, setTab] = useState<Tab>("chapters");
  const [modules, setModules] = useState<ModuleSummary[]>([]);
  const [projects, setProjects] = useState<MiniProject[]>([]);
  const [checklist, setChecklist] = useState<ChecklistItem[]>([]);
  const [appendix, setAppendix] = useState<PythonAppendix | null>(null);
  const [projectDrafts, setProjectDrafts] = useState<Record<string, string>>({});
  const [showRef, setShowRef] = useState<Record<string, boolean>>({});
  const [savedNotice, setSavedNotice] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    setLoading(true);
    setError(null);
    Promise.all([
      api.trackModules("python"),
      api.miniProjects(),
      api.checklist(),
      api.pythonAppendix(),
    ])
      .then(([mods, mps, chks, app]) => {
        setModules(mods);
        setProjects(mps);
        setChecklist(chks);
        setAppendix(app);
        const drafts: Record<string, string> = {};
        for (const mp of mps) {
          drafts[mp.slug] = mp.submitted_code || mp.starter_code;
        }
        setProjectDrafts(drafts);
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

  const handleSaveProject = async (slug: string, status?: MasteryStatus) => {
    setSavedNotice(null);
    try {
      const updated = await api.updateMiniProject(slug, {
        submitted_code: projectDrafts[slug],
        status,
      });
      setProjects((prev) => prev.map((p) => (p.slug === slug ? updated : p)));
      setSavedNotice(`Saved ${updated.title}.`);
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
            All 19 chapters, standard-library reference modules, Chapter 19 mastery checklist, 6
            mini-projects, and appendix from{" "}
            <em>The Python Foundations &amp; Language Mastery Handbook</em>.
          </p>
        </div>

        <div className="inline-flex flex-wrap rounded-xl border border-[#262631] bg-[#121217] p-1">
          {[
            { id: "chapters" as Tab, label: "19 Chapters" },
            { id: "projects" as Tab, label: "6 Mini-Projects" },
            { id: "checklist" as Tab, label: `Checklist (${checkedCount}/${checklist.length})` },
            { id: "appendix" as Tab, label: "Appendix & Docs" },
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

      {savedNotice ? (
        <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-2.5 text-xs font-medium text-emerald-300">
          {savedNotice}
        </div>
      ) : null}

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
                  <span className={m.content_ready ? "text-emerald-300" : "text-[#6b7280]"}>
                    {m.content_ready ? "Interactive Ready" : "Queued"}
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
        <div className="space-y-5">
          {projects.map((mp) => {
            const refOpen = !!showRef[mp.slug];
            return (
              <div key={mp.slug} className="card-surface space-y-4 p-5">
                <div className="flex flex-col justify-between gap-3 sm:flex-row sm:items-center">
                  <div>
                    <span className="flex items-center gap-1.5 font-mono text-xs text-[#facc15]">
                      <FolderGit2 className="h-3.5 w-3.5" /> Mini-Project {mp.order_index}
                    </span>
                    <h2 className="mt-1 text-base font-semibold text-[#f4f4f6]">{mp.title}</h2>
                    <p className="mt-1 text-xs text-[#9ca3af]">{mp.summary}</p>
                  </div>
                  <div className="flex items-center gap-2">
                    <MasteryBadge status={mp.status} />
                    <select
                      aria-label={`Status for ${mp.title}`}
                      value={mp.status}
                      onChange={(e) =>
                        handleSaveProject(mp.slug, e.target.value as MasteryStatus)
                      }
                      className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2 py-1 text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
                    >
                      {PROJECT_STATUSES.map((s) => (
                        <option key={s} value={s}>
                          {s.replace("_", " ")}
                        </option>
                      ))}
                    </select>
                  </div>
                </div>

                <div className="flex flex-wrap gap-1.5">
                  {mp.concepts_used.map((c) => (
                    <span
                      key={c}
                      className="rounded-md border border-[#2c2c38] bg-[#1a1a22] px-2 py-0.5 font-mono text-[11px] text-[#d1d5db]"
                    >
                      {c}
                    </span>
                  ))}
                </div>

                <ul className="space-y-1 text-xs text-[#9ca3af]">
                  {mp.requirements.map((req) => (
                    <li key={req} className="flex items-start gap-2">
                      <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-[#facc15]" />
                      <span>{req}</span>
                    </li>
                  ))}
                </ul>

                <textarea
                  rows={10}
                  value={projectDrafts[mp.slug] ?? mp.starter_code}
                  onChange={(e) =>
                    setProjectDrafts({ ...projectDrafts, [mp.slug]: e.target.value })
                  }
                  className="w-full rounded-xl border border-[#262631] bg-[#0d0d12] p-3.5 font-mono text-xs leading-relaxed text-[#e5e7eb] outline-none focus:border-[#facc15]"
                />

                {refOpen && mp.reference_solution ? (
                  <div className="overflow-hidden rounded-xl border border-emerald-500/30 bg-[#0d0d12]">
                    <div className="border-b border-emerald-500/20 bg-emerald-500/8 px-3 py-1.5 text-[11px] font-semibold text-emerald-300">
                      Reference Solution (try implementing it yourself first!)
                    </div>
                    <pre className="overflow-x-auto p-3.5 font-mono text-xs leading-relaxed text-emerald-100">
                      {mp.reference_solution}
                    </pre>
                  </div>
                ) : null}

                <div className="flex flex-wrap items-center gap-2">
                  <button
                    onClick={() => handleSaveProject(mp.slug)}
                    className="inline-flex items-center gap-1.5 rounded-lg bg-[#facc15] px-3.5 py-1.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                  >
                    <Save className="h-3.5 w-3.5" /> Save Draft to Database
                  </button>
                  {mp.reference_solution ? (
                    <button
                      onClick={() => setShowRef({ ...showRef, [mp.slug]: !refOpen })}
                      className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs font-medium text-[#d1d5db] hover:border-[#facc15]/40"
                    >
                      {refOpen ? (
                        <>
                          <EyeOff className="h-3.5 w-3.5" /> Hide Reference
                        </>
                      ) : (
                        <>
                          <Eye className="h-3.5 w-3.5" /> Show Reference Solution
                        </>
                      )}
                    </button>
                  ) : null}
                </div>
              </div>
            );
          })}
        </div>
      ) : null}

      {tab === "checklist" ? (
        <div className="space-y-4">
          {Object.entries(groupedChecklist).map(([group, items]) => (
            <div key={group} className="card-surface p-5">
              <div className="mb-3 flex items-center justify-between">
                <h2 className="text-sm font-semibold text-[#f4f4f6]">{group}</h2>
                <span className="text-xs text-[#9ca3af]">
                  {items.filter((i) => i.checked).length}/{items.length} checked
                </span>
              </div>
              <div className="space-y-2">
                {items.map((item) => (
                  <button
                    key={item.slug}
                    onClick={() => handleToggleChecklist(item)}
                    className="flex w-full items-center justify-between gap-3 rounded-xl border border-[#262631] bg-[#16161d] px-3.5 py-2.5 text-left text-xs transition hover:border-[#363646]"
                  >
                    <span className="flex items-start gap-3">
                      {item.checked ? (
                        <CheckSquare className="mt-0.5 h-4 w-4 shrink-0 text-[#facc15]" />
                      ) : (
                        <Square className="mt-0.5 h-4 w-4 shrink-0 text-[#6b7280]" />
                      )}
                      <span className={item.checked ? "text-[#f4f4f6]" : "text-[#d1d5db]"}>
                        {item.label}
                      </span>
                    </span>
                    {item.verified_by_evidence ? (
                      <span className="inline-flex shrink-0 items-center gap-1 rounded-full bg-emerald-500/12 px-2 py-0.5 text-[10px] font-medium text-emerald-300">
                        <CheckCircle2 className="h-3 w-3" /> Verified
                      </span>
                    ) : null}
                  </button>
                ))}
              </div>
            </div>
          ))}
        </div>
      ) : null}

      {tab === "appendix" && appendix ? (
        <div className="space-y-5">
          <div className="card-surface overflow-x-auto p-5">
            <h2 className="mb-3 text-sm font-semibold text-[#f4f4f6]">
              Appendix — Quick Python Module Index
            </h2>
            <table className="w-full text-left text-xs">
              <thead className="border-b border-[#262631] text-[#facc15]">
                <tr>
                  <th className="px-3 py-2 font-semibold">Module</th>
                  <th className="px-3 py-2 font-semibold">Remember these tools</th>
                  <th className="px-3 py-2 font-semibold">Typical reason to use it</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#1e1e27]">
                {appendix.module_index.map((row) => (
                  <tr key={row.module} className="hover:bg-[#16161d]">
                    <td className="px-3 py-2 font-mono text-[#f4f4f6]">{row.module}</td>
                    <td className="px-3 py-2 font-mono text-[#d1d5db]">{row.tools}</td>
                    <td className="px-3 py-2 text-[#9ca3af]">{row.reason}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="card-surface p-5">
            <h2 className="mb-3 text-sm font-semibold text-[#f4f4f6]">
              Official Python 3 Documentation Links ({appendix.official_links.length})
            </h2>
            <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
              {appendix.official_links.map((lnk) => (
                <a
                  key={lnk.url}
                  href={lnk.url}
                  target="_blank"
                  rel="noreferrer"
                  className="flex items-center justify-between rounded-xl border border-[#262631] bg-[#16161d] px-3.5 py-2.5 text-xs text-[#f4f4f6] transition hover:border-[#facc15]/40 hover:text-[#facc15]"
                >
                  <span>{lnk.label}</span>
                  <ExternalLink className="h-3.5 w-3.5 shrink-0 text-[#9ca3af]" />
                </a>
              ))}
            </div>
          </div>
        </div>
      ) : null}
    </div>
  );
}
