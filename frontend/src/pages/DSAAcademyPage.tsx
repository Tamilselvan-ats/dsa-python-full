import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight } from "lucide-react";
import { api } from "../api/client";
import type { ModuleSummary } from "../types";
import { ErrorBanner, LoadingState, ProgressBar } from "../components/UI";

export function DSAAcademyPage() {
  const [modules, setModules] = useState<ModuleSummary[]>([]);
  const [filter, setFilter] = useState<string>("all");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const load = () => {
    setLoading(true);
    setError(null);
    api
      .trackModules("dsa")
      .then(setModules)
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(load, []);

  if (loading) return <LoadingState label="Loading DSA Academy modules..." />;
  if (error) return <ErrorBanner message={error} onRetry={load} />;

  const levels = ["all", "foundation", "core", "intermediate", "advanced"];
  const visible = filter === "all" ? modules : modules.filter((m) => m.level === filter);

  return (
    <div className="space-y-6">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Interview-Grade Curriculum
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">DSA Academy</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            15 core modules plus an advanced interview extension module — progressing from
            complexity foundations to DP, Graphs, Tries, and interview problem-solving patterns.
          </p>
        </div>

        <div className="flex flex-wrap gap-1.5">
          {levels.map((lvl) => (
            <button
              key={lvl}
              onClick={() => setFilter(lvl)}
              className={`rounded-lg border px-3 py-1.5 text-xs font-medium capitalize transition ${
                filter === lvl
                  ? "border-[#facc15] bg-[#facc15] text-[#0b0b0e]"
                  : "border-[#262631] bg-[#121217] text-[#9ca3af] hover:text-[#f4f4f6]"
              }`}
            >
              {lvl}
            </button>
          ))}
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {visible.map((m) => (
          <Link
            key={m.slug}
            to={`/modules/${m.slug}`}
            className="card-surface group flex flex-col justify-between p-5 transition hover:border-[#facc15]/40"
          >
            <div>
              <div className="flex items-center justify-between">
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
                  {m.content_ready ? "Interactive Ready" : "Queued: M3"}
                </span>
              </div>
              <ProgressBar percent={m.progress_percent} />
              <div className="flex items-center justify-end text-xs font-medium text-[#facc15]">
                Open module <ArrowRight className="ml-1 h-3 w-3" />
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
