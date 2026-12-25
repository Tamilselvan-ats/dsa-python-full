import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import type { AnalyticsData, MasteryStatus } from "../types";
import {
  EmptyState,
  ErrorBanner,
  LoadingState,
  MasteryBadge,
  ProgressBar,
} from "../components/UI";

const STATE_LABELS: Record<MasteryStatus, string> = {
  NOT_STARTED: "Not Started",
  IN_PROGRESS: "In Progress",
  PRACTICING: "Practicing",
  NEEDS_REVISION: "Needs Revision",
  MASTERED: "Mastered",
};

export function AnalyticsPage() {
  const [data, setData] = useState<AnalyticsData | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    setError(null);
    api
      .analytics()
      .then(setData)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, []);

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!data) return <LoadingState label="Computing live analytics..." />;

  const totalTopics = Object.values(data.state_distribution).reduce((a, b) => a + b, 0);
  const maxActions = Math.max(1, ...data.activity_14d.map((d) => d.actions));
  const pythonCats = data.category_breakdown.filter((c) => c.track_slug === "python");
  const dsaCats = data.category_breakdown.filter((c) => c.track_slug === "dsa");
  const totalAccepted =
    data.submission_ratio.independent_accepted + data.submission_ratio.hinted_accepted;
  const indepPct = totalAccepted
    ? Math.round((data.submission_ratio.independent_accepted / totalAccepted) * 100)
    : 0;

  return (
    <div className="space-y-6">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Real Database Metrics
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">Progress &amp; Analytics</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Every metric below is calculated live from SQLite — zero hardcoded charts.
        </p>
      </div>

      {/* Headline Stats */}
      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {[
          { label: "Current Streak", value: `${data.streak_days}d` },
          { label: "Total Time Logged", value: `${data.total_time_minutes} min` },
          { label: "Independent Solves", value: String(data.independent_solves) },
          { label: "Hints Used / Fails", value: `${data.hints_used} / ${data.failed_attempts}` },
        ].map((stat) => (
          <div key={stat.label} className="card-surface p-5">
            <div className="text-xs text-[#9ca3af]">{stat.label}</div>
            <div className="mt-1 text-2xl font-bold text-[#f4f4f6]">{stat.value}</div>
          </div>
        ))}
      </section>

      {/* Difficulty Accuracy + Independent vs Hinted */}
      <section className="grid gap-4 lg:grid-cols-3">
        {data.difficulty_stats.map((ds) => (
          <div key={ds.difficulty} className="card-surface space-y-2 p-5">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold uppercase tracking-wider capitalize text-[#facc15]">
                {ds.difficulty} Problems
              </span>
              <span className="text-xs text-[#9ca3af]">
                {ds.solved_problems}/{ds.total_problems} solved
              </span>
            </div>
            <div className="text-xl font-bold text-[#f4f4f6]">{ds.accuracy_percent}%</div>
            <ProgressBar percent={ds.accuracy_percent} />
            <div className="text-[11px] text-[#6b7280]">
              {ds.accepted} accepted / {ds.attempts} total submissions
            </div>
          </div>
        ))}
      </section>

      <section className="grid gap-4 lg:grid-cols-2">
        <div className="card-surface space-y-3 p-5">
          <div className="flex items-center justify-between">
            <h2 className="text-sm font-semibold text-[#f4f4f6]">Python Mastery by Category</h2>
            <span className="text-xs text-[#facc15]">{data.python.progress_percent}%</span>
          </div>
          <div className="space-y-2.5">
            {pythonCats.map((cat) => (
              <div key={cat.category}>
                <div className="mb-1 flex justify-between text-xs">
                  <span className="capitalize text-[#d1d5db]">
                    {cat.category.replace("-", " ")}
                  </span>
                  <span className="text-[#9ca3af]">
                    {cat.mastered}/{cat.total} ({cat.percent}%)
                  </span>
                </div>
                <ProgressBar percent={cat.percent} />
              </div>
            ))}
          </div>
        </div>

        <div className="card-surface space-y-3 p-5">
          <div className="flex items-center justify-between">
            <h2 className="text-sm font-semibold text-[#f4f4f6]">DSA Mastery by Category</h2>
            <span className="text-xs text-[#facc15]">{data.dsa.progress_percent}%</span>
          </div>
          <div className="space-y-2.5">
            {dsaCats.map((cat) => (
              <div key={cat.category}>
                <div className="mb-1 flex justify-between text-xs">
                  <span className="capitalize text-[#d1d5db]">
                    {cat.category.replace("-", " ")}
                  </span>
                  <span className="text-[#9ca3af]">
                    {cat.mastered}/{cat.total} ({cat.percent}%)
                  </span>
                </div>
                <ProgressBar percent={cat.percent} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="grid gap-4 lg:grid-cols-2">
        <div className="card-surface p-5">
          <h2 className="text-sm font-semibold text-[#f4f4f6]">Mastery State Distribution</h2>
          <div className="mt-4 space-y-3">
            {(Object.keys(STATE_LABELS) as MasteryStatus[]).map((state) => {
              const count = data.state_distribution[state] ?? 0;
              const pct = totalTopics ? (count / totalTopics) * 100 : 0;
              return (
                <div key={state}>
                  <div className="mb-1 flex justify-between text-xs">
                    <span className="text-[#d1d5db]">{STATE_LABELS[state]}</span>
                    <span className="text-[#9ca3af]">
                      {count} ({Math.round(pct)}%)
                    </span>
                  </div>
                  <ProgressBar percent={pct} />
                </div>
              );
            })}
          </div>
        </div>

        <div className="card-surface flex flex-col justify-between p-5">
          <div>
            <h2 className="text-sm font-semibold text-[#f4f4f6]">Last 14 Days Activity</h2>
            <div className="mt-6 flex h-36 items-end justify-between gap-1.5">
              {data.activity_14d.map((d) => {
                const heightPct = d.actions > 0 ? Math.max(12, (d.actions / maxActions) * 100) : 4;
                return (
                  <div key={d.date} className="flex flex-1 flex-col items-center gap-1.5">
                    <div
                      title={`${d.date}: ${d.actions} actions, ${d.minutes} min`}
                      className={`w-full rounded-t ${
                        d.actions > 0 ? "bg-[#facc15]" : "bg-[#22222c]"
                      }`}
                      style={{ height: `${heightPct}%` }}
                    />
                    <span className="text-[9px] text-[#6b7280]">{d.date.slice(8)}</span>
                  </div>
                );
              })}
            </div>
          </div>

          <div className="mt-5 border-t border-[#22222c] pt-4 text-xs">
            <div className="mb-1.5 flex justify-between">
              <span className="text-[#9ca3af]">Independent vs Hinted Accepted</span>
              <span className="font-semibold text-[#f4f4f6]">
                {totalAccepted ? `${indepPct}% independent` : "No accepted submissions yet"}
              </span>
            </div>
            <ProgressBar percent={indepPct} />
          </div>
        </div>
      </section>

      <section className="grid gap-4 lg:grid-cols-2">
        <div className="card-surface p-5">
          <h2 className="mb-3 text-sm font-semibold text-[#f4f4f6]">Weakest Topics Ranking</h2>
          {data.weakest_topics.length === 0 ? (
            <EmptyState
              title="No weak topics detected yet"
              description="Topics with failed attempts or scores below 70% appear here automatically."
            />
          ) : (
            <div className="space-y-2">
              {data.weakest_topics.map((wt) => (
                <Link
                  key={wt.topic_slug}
                  to={`/topics/${wt.topic_slug}`}
                  className="flex items-center justify-between gap-2 rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2.5 text-xs hover:border-[#facc15]/40"
                >
                  <div className="min-w-0">
                    <span className="mr-2 font-mono text-[#facc15]">{wt.module_code}</span>
                    <span className="font-medium text-[#f4f4f6]">{wt.topic_title}</span>
                    <div className="mt-0.5 text-[10px] text-[#9ca3af]">
                      Fails: {wt.failed_attempts}
                      {wt.best_assessment_score !== null
                        ? ` • Best Quiz: ${wt.best_assessment_score}%`
                        : ""}
                    </div>
                  </div>
                  <MasteryBadge status={wt.status} />
                </Link>
              ))}
            </div>
          )}
        </div>

        <div className="card-surface p-5">
          <h2 className="mb-3 text-sm font-semibold text-[#f4f4f6]">Mistakes by Category</h2>
          {data.mistakes_by_category.length === 0 ? (
            <EmptyState
              title="No mistake telemetry yet"
              description="Category breakdowns appear automatically as you log errors from assessments and coding submissions."
            />
          ) : (
            <div className="grid gap-2 sm:grid-cols-2">
              {data.mistakes_by_category.map((m) => (
                <div
                  key={m.category}
                  className="flex items-center justify-between rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2.5 text-xs"
                >
                  <span className="capitalize text-[#d1d5db]">{m.category}</span>
                  <span className="font-semibold text-[#facc15]">{m.count}</span>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  );
}
