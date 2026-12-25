import { useEffect, useState } from "react";
import { api } from "../api/client";
import type { AnalyticsData, MasteryStatus } from "../types";
import { EmptyState, ErrorBanner, LoadingState, ProgressBar } from "../components/UI";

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

  return (
    <div className="space-y-6">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Real Database Metrics
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">Progress &amp; Analytics</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Every metric below is calculated live from your SQLite database — zero hardcoded charts.
        </p>
      </div>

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

        <div className="card-surface p-5">
          <h2 className="text-sm font-semibold text-[#f4f4f6]">Last 14 Days Activity</h2>
          <div className="mt-6 flex h-40 items-end justify-between gap-1.5">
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
      </section>

      <section className="card-surface p-5">
        <h2 className="mb-3 text-sm font-semibold text-[#f4f4f6]">Mistakes by Category</h2>
        {data.mistakes_by_category.length === 0 ? (
          <EmptyState
            title="No mistake telemetry yet"
            description="Category breakdowns appear automatically as you log errors from assessments and coding submissions."
          />
        ) : (
          <div className="grid gap-2 sm:grid-cols-3">
            {data.mistakes_by_category.map((m) => (
              <div
                key={m.category}
                className="flex items-center justify-between rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2 text-xs"
              >
                <span className="capitalize text-[#d1d5db]">{m.category}</span>
                <span className="font-semibold text-[#facc15]">{m.count}</span>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
