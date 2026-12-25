import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowRight,
  BookOpen,
  Clock,
  Flame,
  RotateCcw,
  Target,
  TriangleAlert,
} from "lucide-react";
import { api } from "../api/client";
import type { DashboardData } from "../types";
import {
  EmptyState,
  ErrorBanner,
  LoadingState,
  MasteryBadge,
  ProgressBar,
  ProgressRing,
} from "../components/UI";

export function DashboardPage() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    setError(null);
    api
      .dashboard()
      .then(setData)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, []);

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!data) return <LoadingState label="Loading your academy dashboard..." />;

  const next = data.recommended_next_lesson;
  const dailyMinPct =
    data.daily_target.minutes_target > 0
      ? Math.min(100, (data.daily_target.minutes_today / data.daily_target.minutes_target) * 100)
      : 0;
  const dailyProbPct =
    data.daily_target.problem_target > 0
      ? Math.min(
          100,
          (data.daily_target.problems_solved_today / data.daily_target.problem_target) * 100
        )
      : 0;

  return (
    <div className="space-y-6">
      {/* Welcome Header */}
      <section className="card-surface relative overflow-hidden p-6 sm:p-7">
        <div className="flex flex-col justify-between gap-6 lg:flex-row lg:items-center">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 rounded-full border border-[#facc15]/30 bg-[#facc15]/10 px-3 py-1 text-[11px] font-medium text-[#facc15]">
              <span>Target: {data.target_company}</span>
            </div>
            <h1 className="text-2xl font-bold tracking-tight text-[#f4f4f6] sm:text-3xl">
              Personal Coding Academy
            </h1>
            <p className="max-w-2xl text-sm leading-relaxed text-[#9ca3af]">
              Concept-first Python mastery, product-company DSA preparation, evidence-gated
              progress tracking, and spaced revision — all computed live from your database.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <div className="flex items-center gap-2.5 rounded-xl border border-[#262631] bg-[#16161d] px-4 py-2.5">
              <Flame className="h-4 w-4 text-[#facc15]" />
              <div>
                <div className="text-[11px] text-[#9ca3af]">Streak</div>
                <div className="text-sm font-semibold text-[#f4f4f6]">
                  {data.streak_days} {data.streak_days === 1 ? "day" : "days"}
                </div>
              </div>
            </div>

            {next ? (
              <Link
                to={`/modules/${next.module_slug}`}
                className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-4 py-3 text-sm font-semibold text-[#0b0b0e] transition hover:bg-[#eab308]"
              >
                Continue Learning
                <ArrowRight className="h-4 w-4" />
              </Link>
            ) : null}
          </div>
        </div>
      </section>

      {/* Core Progress Row */}
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        <div className="card-surface flex items-center gap-5 p-5">
          <ProgressRing percent={data.python_progress.progress_percent} label="Mastered" />
          <div className="min-w-0 flex-1 space-y-1">
            <div className="text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
              Python Mastery Academy
            </div>
            <div className="text-lg font-semibold text-[#f4f4f6]">
              {data.python_progress.mastered_count} / {data.python_progress.topic_count} topics
            </div>
            <div className="text-xs text-[#9ca3af]">
              {data.python_progress.module_count} chapters • {data.mini_projects.mastered}/
              {data.mini_projects.total} mini-projects
            </div>
            <Link
              to="/python"
              className="mt-1 inline-flex items-center gap-1 text-xs font-medium text-[#facc15] hover:underline"
            >
              Open Python Academy <ArrowRight className="h-3 w-3" />
            </Link>
          </div>
        </div>

        <div className="card-surface flex items-center gap-5 p-5">
          <ProgressRing percent={data.dsa_progress.progress_percent} label="Mastered" />
          <div className="min-w-0 flex-1 space-y-1">
            <div className="text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
              DSA Academy
            </div>
            <div className="text-lg font-semibold text-[#f4f4f6]">
              {data.dsa_progress.mastered_count} / {data.dsa_progress.topic_count} topics
            </div>
            <div className="text-xs text-[#9ca3af]">
              {data.dsa_progress.module_count} modules • {data.problems.solved}/
              {data.problems.total} problems solved
            </div>
            <Link
              to="/dsa"
              className="mt-1 inline-flex items-center gap-1 text-xs font-medium text-[#facc15] hover:underline"
            >
              Open DSA Academy <ArrowRight className="h-3 w-3" />
            </Link>
          </div>
        </div>

        <div className="card-surface p-5 md:col-span-2 xl:col-span-1">
          <div className="flex items-center justify-between">
            <span className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
              <Target className="h-3.5 w-3.5 text-[#facc15]" />
              Daily Practice Target
            </span>
            <Link to="/settings" className="text-xs text-[#9ca3af] hover:text-[#facc15]">
              Edit
            </Link>
          </div>
          <div className="mt-4 space-y-3">
            <div>
              <div className="mb-1 flex justify-between text-xs">
                <span className="text-[#9ca3af]">Study Time</span>
                <span className="font-medium text-[#f4f4f6]">
                  {data.daily_target.minutes_today} / {data.daily_target.minutes_target} min
                </span>
              </div>
              <ProgressBar percent={dailyMinPct} />
            </div>
            <div>
              <div className="mb-1 flex justify-between text-xs">
                <span className="text-[#9ca3af]">Problems Solved Today</span>
                <span className="font-medium text-[#f4f4f6]">
                  {data.daily_target.problems_solved_today} / {data.daily_target.problem_target}
                </span>
              </div>
              <ProgressBar percent={dailyProbPct} />
            </div>
            <div className="pt-1 text-xs text-[#6b7280]">
              Active track:{" "}
              <span className="font-medium capitalize text-[#f4f4f6]">{data.active_track}</span> •
              Handbook checklist: {data.checklist.checked}/{data.checklist.total}
            </div>
          </div>
        </div>
      </section>

      {/* Recommended Next + Quick Snapshot */}
      <section className="grid gap-4 lg:grid-cols-3">
        <div className="card-surface p-5 lg:col-span-2">
          <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
            <BookOpen className="h-3.5 w-3.5 text-[#facc15]" />
            Recommended Next Lesson
          </div>
          {next ? (
            <div className="mt-4 flex flex-col justify-between gap-4 rounded-xl border border-[#262631] bg-[#16161d] p-4 sm:flex-row sm:items-center">
              <div className="space-y-1.5">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="rounded bg-[#262631] px-2 py-0.5 font-mono text-[11px] font-medium text-[#facc15]">
                    {next.module_code}
                  </span>
                  <MasteryBadge status={next.status} />
                  {!next.content_ready ? (
                    <span className="rounded border border-[#2e2e3b] px-2 py-0.5 text-[11px] text-[#9ca3af]">
                      Lesson content queued (M2/M3)
                    </span>
                  ) : null}
                </div>
                <h2 className="text-base font-semibold text-[#f4f4f6]">{next.topic_title}</h2>
                <p className="text-xs text-[#9ca3af]">
                  {next.module_title} • ~{next.estimated_minutes} min
                </p>
              </div>
              <Link
                to={`/modules/${next.module_slug}`}
                className="inline-flex shrink-0 items-center gap-1.5 rounded-lg border border-[#facc15]/40 bg-[#facc15]/10 px-3.5 py-2 text-xs font-semibold text-[#facc15] hover:bg-[#facc15]/20"
              >
                Inspect Unit <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </div>
          ) : (
            <div className="mt-4">
              <EmptyState
                title="Track complete"
                description="Every topic in your active track is mastered. Switch tracks in Settings or review your Revision Centre."
              />
            </div>
          )}

          {/* Weakest Topics */}
          <div className="mt-6">
            <div className="mb-3 flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
              <TriangleAlert className="h-3.5 w-3.5 text-rose-400" />
              Weakest Topics
            </div>
            {data.weakest_topics.length === 0 ? (
              <EmptyState
                title="No weak topics flagged yet"
                description="Once you take assessments and submit code solutions, repeated mistakes and low-scoring topics will surface here automatically."
              />
            ) : (
              <div className="space-y-2">
                {data.weakest_topics.map((wt) => (
                  <div
                    key={wt.topic_slug}
                    className="flex items-center justify-between rounded-xl border border-[#262631] bg-[#16161d] px-4 py-3 text-sm"
                  >
                    <div>
                      <span className="mr-2 font-mono text-xs text-[#facc15]">
                        {wt.module_code}
                      </span>
                      <span className="font-medium text-[#f4f4f6]">{wt.topic_title}</span>
                    </div>
                    <MasteryBadge status={wt.status} />
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Right column: Revisions & Recent Activity */}
        <div className="space-y-4">
          <div className="card-surface p-5">
            <div className="mb-3 flex items-center justify-between">
              <span className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
                <RotateCcw className="h-3.5 w-3.5 text-[#facc15]" />
                Upcoming Revisions
              </span>
              <Link to="/revision" className="text-xs text-[#facc15] hover:underline">
                View all
              </Link>
            </div>
            {data.upcoming_revisions.length === 0 ? (
              <p className="text-xs leading-relaxed text-[#6b7280]">
                No revisions scheduled yet. Spaced repetition items are created automatically as
                you master topics or log mistakes.
              </p>
            ) : (
              <ul className="space-y-2">
                {data.upcoming_revisions.map((r) => (
                  <li
                    key={r.id}
                    className="flex items-center justify-between rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2 text-xs"
                  >
                    <span className="truncate font-medium text-[#f4f4f6]">{r.title}</span>
                    <span className={r.is_overdue ? "text-rose-400" : "text-[#9ca3af]"}>
                      {r.is_overdue ? "Overdue" : r.due_at.slice(0, 10)}
                    </span>
                  </li>
                ))}
              </ul>
            )}
          </div>

          <div className="card-surface p-5">
            <div className="mb-3 flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-[#9ca3af]">
              <Clock className="h-3.5 w-3.5 text-[#facc15]" />
              Recent Activity
            </div>
            {data.recent_activity.length === 0 ? (
              <p className="text-xs leading-relaxed text-[#6b7280]">
                Your study log is empty. No fake activity is displayed — sessions appear here as
                you learn, practice, and solve problems.
              </p>
            ) : (
              <ul className="space-y-2">
                {data.recent_activity.map((act) => (
                  <li
                    key={act.id}
                    className="rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2 text-xs"
                  >
                    <div className="font-medium text-[#f4f4f6]">{act.summary}</div>
                    <div className="mt-0.5 text-[#6b7280]">
                      {act.study_date} • {act.section}
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
