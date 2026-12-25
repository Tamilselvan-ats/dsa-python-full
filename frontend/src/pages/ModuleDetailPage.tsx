import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft, ArrowRight, Info } from "lucide-react";
import { api } from "../api/client";
import type { ModuleDetail } from "../types";
import { ErrorBanner, LoadingState, MasteryBadge, ProgressBar } from "../components/UI";

export function ModuleDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const [mod, setMod] = useState<ModuleDetail | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    if (!slug) return;
    setError(null);
    api
      .moduleDetail(slug)
      .then(setMod)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, [slug]);

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!mod) return <LoadingState label="Loading module syllabus..." />;

  const backTo = mod.track_slug === "dsa" ? "/dsa" : "/python";

  return (
    <div className="space-y-6">
      <Link
        to={backTo}
        className="inline-flex items-center gap-1.5 text-xs font-medium text-[#9ca3af] hover:text-[#facc15]"
      >
        <ArrowLeft className="h-3.5 w-3.5" /> Back to{" "}
        {mod.track_slug === "dsa" ? "DSA Academy" : "Python Mastery Academy"}
      </Link>

      <div className="card-surface p-6">
        <div className="flex flex-wrap items-center gap-2">
          <span className="rounded bg-[#22222c] px-2.5 py-0.5 font-mono text-xs font-semibold text-[#facc15]">
            {mod.code}
          </span>
          <span className="rounded border border-[#2e2e3b] px-2 py-0.5 text-[11px] capitalize text-[#9ca3af]">
            {mod.level}
          </span>
          <span className="rounded border border-[#2e2e3b] px-2 py-0.5 text-[11px] capitalize text-[#9ca3af]">
            Source: {mod.source_ref}
          </span>
        </div>
        <h1 className="mt-3 text-2xl font-bold tracking-tight text-[#f4f4f6]">{mod.title}</h1>
        <p className="mt-2 max-w-3xl text-sm text-[#9ca3af]">{mod.summary}</p>
        <div className="mt-4 max-w-md space-y-1.5">
          <div className="flex justify-between text-xs text-[#9ca3af]">
            <span>Mastery progress</span>
            <span>
              {mod.mastered_count} / {mod.topic_count} mastered ({mod.progress_percent}%)
            </span>
          </div>
          <ProgressBar percent={mod.progress_percent} />
        </div>
      </div>

      {!mod.content_ready ? (
        <div className="flex items-start gap-3 rounded-xl border border-[#facc15]/25 bg-[#facc15]/8 p-4 text-xs leading-relaxed text-[#e5e7eb]">
          <Info className="mt-0.5 h-4 w-4 shrink-0 text-[#facc15]" />
          <div>
            <strong>Milestone 1 Syllabus Registered:</strong> All canonical topics for{" "}
            <span className="font-medium text-[#facc15]">{mod.code}</span> are tracked in SQLite.
            Full interactive lessons (concept explanations, line-by-line demos, progressive hints,
            Pyodide coding exercises, and mastery assessments) populate in{" "}
            <strong>{mod.track_slug === "dsa" ? "Milestone 3" : "Milestone 2"}</strong>. Topics
            cannot be marked Mastered without real assessment evidence.
          </div>
        </div>
      ) : null}

      <div className="space-y-3">
        {mod.topics.map((t) => (
          <Link
            key={t.slug}
            to={`/topics/${t.slug}`}
            className="card-surface group flex flex-col justify-between gap-3 p-4 transition hover:border-[#facc15]/40 sm:flex-row sm:items-center"
          >
            <div className="space-y-1">
              <div className="flex items-center gap-2.5">
                <span className="font-mono text-xs text-[#6b7280]">
                  {String(t.order_index).padStart(2, "0")}
                </span>
                <h2 className="text-sm font-semibold text-[#f4f4f6] group-hover:text-[#facc15]">
                  {t.title}
                </h2>
              </div>
              <p className="pl-7 text-xs text-[#9ca3af]">
                {t.summary} • ~{t.estimated_minutes} min
                {t.progress.best_assessment_score !== null
                  ? ` • Quiz: ${t.progress.best_assessment_score}%`
                  : ""}
              </p>
            </div>
            <div className="flex shrink-0 items-center gap-3 pl-7 sm:pl-0">
              <MasteryBadge status={t.progress.status} />
              <ArrowRight className="h-4 w-4 text-[#6b7280] transition group-hover:translate-x-0.5 group-hover:text-[#facc15]" />
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
