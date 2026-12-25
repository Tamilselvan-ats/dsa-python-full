import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  CheckCircle2,
  ClipboardCheck,
  Code2,
  ExternalLink,
  Eye,
  EyeOff,
  Lightbulb,
  Lock,
  Play,
  Sparkles,
  Trophy,
  Wrench,
  XCircle,
} from "lucide-react";
import { api } from "../api/client";
import type { TopicAssessResponse, TopicDetail } from "../types";
import { ErrorBanner, LoadingState, MasteryBadge, ProgressBar } from "../components/UI";
import { VisualDryRunPlayer } from "../components/VisualDryRunPlayer";

type StageId = "concept" | "demos" | "guided" | "independent" | "assessment" | "completion";

const STAGES: Array<{ id: StageId; label: string; short: string; icon: typeof BookOpen }> = [
  { id: "concept", label: "A. Concept", short: "Concept", icon: BookOpen },
  { id: "demos", label: "B. Code Demos", short: "Demos", icon: Code2 },
  { id: "guided", label: "C. Guided Practice", short: "Guided", icon: Lightbulb },
  { id: "independent", label: "D. Independent", short: "Practice", icon: Wrench },
  { id: "assessment", label: "E. Assessment", short: "Quiz", icon: ClipboardCheck },
  { id: "completion", label: "F. Completion", short: "Mastery", icon: Trophy },
];

export function TopicDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const [topic, setTopic] = useState<TopicDetail | null>(null);
  const [stage, setStage] = useState<StageId>("concept");
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  // Guided practice progressive hint & solution reveal state
  const [revealedHints, setRevealedHints] = useState<Record<string, number>>({});
  const [revealedSolutions, setRevealedSolutions] = useState<Record<string, boolean>>({});
  const [draftCode, setDraftCode] = useState<Record<string, string>>({});

  // Assessment state
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [assessResult, setAssessResult] = useState<TopicAssessResponse | null>(null);
  const [submitting, setSubmitting] = useState(false);

  // Blockers shown when clicking Request Mastery
  const [blockers, setBlockers] = useState<string[]>([]);

  const load = () => {
    if (!slug) return;
    setError(null);
    setNotice(null);
    setAssessResult(null);
    setAnswers({});
    setBlockers([]);
    api
      .topicDetail(slug)
      .then(setTopic)
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, [slug]);

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!topic) return <LoadingState label="Loading interactive lesson..." />;

  const c = topic.content;
  const completedSteps = topic.progress.completed_steps || [];
  const stepPct = Math.round((completedSteps.length / STAGES.length) * 100);

  const markStep = async (
    stepId: StageId,
    extra: {
      independent_solve_delta?: number;
      hints_used_delta?: number;
      request_mastery?: boolean;
      time_spent_seconds?: number;
    } = {}
  ) => {
    setError(null);
    setNotice(null);
    try {
      const res = await api.updateTopicProgress(topic.slug, {
        completed_step: stepId,
        time_spent_seconds: extra.time_spent_seconds ?? 60,
        independent_solve_delta: extra.independent_solve_delta ?? 0,
        hints_used_delta: extra.hints_used_delta ?? 0,
        request_mastery: extra.request_mastery ?? false,
      });
      setTopic({ ...topic, progress: res.progress });
      setBlockers(res.mastery_blockers);
      if (res.mastery_granted) {
        setNotice("Mastered! Spaced revision scheduled automatically in your Revision Centre.");
      } else if (extra.request_mastery) {
        setNotice("Mastery is gated — complete the remaining evidence items below.");
      } else {
        setNotice(`Marked '${stepId}' complete.`);
      }
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const revealNextHint = async (exId: string, maxHints: number) => {
    const current = revealedHints[exId] ?? 0;
    if (current < maxHints) {
      setRevealedHints({ ...revealedHints, [exId]: current + 1 });
      await api
        .updateTopicProgress(topic.slug, { hints_used_delta: 1 })
        .then((res) => setTopic({ ...topic, progress: res.progress }))
        .catch(() => {});
    }
  };

  const submitAssessment = async () => {
    const qs = c.assessment_items ?? [];
    if (qs.length === 0) return;
    setSubmitting(true);
    setError(null);
    setNotice(null);
    try {
      const res = await api.assessTopic(topic.slug, {
        answers,
        time_spent_seconds: 120,
      });
      setAssessResult(res);
      setTopic({ ...topic, progress: res.progress });
      setBlockers(res.mastery_blockers);
      if (res.mastery_granted) {
        setNotice("Passed and Mastered! Revision scheduled and checklist evidence updated.");
      } else if (res.passed) {
        setNotice("Assessment passed! Complete one independent practice item to unlock Mastered.");
      } else {
        setNotice("Missed items were logged to your Revision Centre for targeted review.");
      }
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setSubmitting(false);
    }
  };

  const goNextStage = () => {
    const idx = STAGES.findIndex((s) => s.id === stage);
    if (idx < STAGES.length - 1) {
      setStage(STAGES[idx + 1].id);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <Link
          to={`/modules/${topic.module_slug}`}
          className="inline-flex items-center gap-1.5 text-xs font-medium text-[#9ca3af] hover:text-[#facc15]"
        >
          <ArrowLeft className="h-3.5 w-3.5" /> Back to {topic.module_title}
        </Link>

        <div className="flex items-center gap-2">
          <span className="rounded border border-[#2e2e3b] bg-[#16161d] px-2 py-0.5 text-[11px] capitalize text-[#9ca3af]">
            Source: {topic.source_ref}
          </span>
          <MasteryBadge status={topic.progress.status} />
        </div>
      </div>

      {/* Topic Header */}
      <div className="card-surface p-6">
        <div className="flex flex-col justify-between gap-4 lg:flex-row lg:items-center">
          <div className="space-y-1.5">
            <h1 className="text-xl font-bold tracking-tight text-[#f4f4f6] sm:text-2xl">
              {topic.title}
            </h1>
            <p className="max-w-3xl text-sm text-[#9ca3af]">{topic.summary}</p>
          </div>
          <div className="w-full max-w-xs space-y-1.5">
            <div className="flex justify-between text-xs text-[#9ca3af]">
              <span>Teaching steps</span>
              <span>
                {completedSteps.length}/{STAGES.length} ({stepPct}%)
              </span>
            </div>
            <ProgressBar percent={stepPct} />
          </div>
        </div>

        {/* Handbook Learning Loop pill bar */}
        {c.learning_loop && c.learning_loop.length > 0 ? (
          <div className="mt-4 flex flex-wrap items-center gap-1.5 border-t border-[#22222c] pt-3 text-[11px] text-[#9ca3af]">
            <span className="mr-1 font-semibold text-[#facc15]">Loop:</span>
            {c.learning_loop.map((step, i) => (
              <span key={step} className="inline-flex items-center gap-1.5">
                <span className="rounded bg-[#1a1a22] px-2 py-0.5 text-[#d1d5db]">{step}</span>
                {i < c.learning_loop!.length - 1 ? <span>→</span> : null}
              </span>
            ))}
          </div>
        ) : null}
      </div>

      {/* 6-Stage Stepper */}
      <div className="grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-6">
        {STAGES.map(({ id, label, icon: Icon }) => {
          const active = stage === id;
          const done = completedSteps.includes(id);
          return (
            <button
              key={id}
              onClick={() => setStage(id)}
              className={`flex items-center justify-between gap-2 rounded-xl border px-3 py-2.5 text-xs font-medium transition ${
                active
                  ? "border-[#facc15] bg-[#facc15]/12 text-[#facc15]"
                  : done
                  ? "border-emerald-500/30 bg-emerald-500/8 text-emerald-300"
                  : "border-[#262631] bg-[#121217] text-[#9ca3af] hover:border-[#363646] hover:text-[#f4f4f6]"
              }`}
            >
              <span className="flex items-center gap-1.5 truncate">
                <Icon className="h-3.5 w-3.5 shrink-0" />
                <span className="truncate">{label}</span>
              </span>
              {done ? <CheckCircle2 className="h-3.5 w-3.5 shrink-0" /> : null}
            </button>
          );
        })}
      </div>

      {notice ? (
        <div className="rounded-xl border border-[#facc15]/30 bg-[#facc15]/10 px-4 py-3 text-xs font-medium text-[#facc15]">
          {notice}
        </div>
      ) : null}

      {!topic.content_ready ? (
        <div className="card-surface p-6 text-sm text-[#9ca3af]">
          Full interactive content for this unit is queued in a later milestone (DSA Academy fills in
          Milestone 3).
        </div>
      ) : (
        <div className="space-y-5">
          {/* STAGE A: CONCEPT */}
          {stage === "concept" ? (
            <div className="space-y-5">
              {c.why_it_exists ? (
                <div className="card-surface border-l-4 border-l-[#facc15] p-5">
                  <div className="text-[11px] font-semibold uppercase tracking-wider text-[#facc15]">
                    Why This Exists &amp; What Problem It Solves
                  </div>
                  <p className="mt-1.5 text-sm leading-relaxed text-[#f4f4f6]">{c.why_it_exists}</p>
                </div>
              ) : null}

              <div className="card-surface space-y-3 p-6">
                <h2 className="text-base font-semibold text-[#f4f4f6]">Foundational Explanation</h2>
                {(c.concept_paragraphs ?? []).map((para, i) => (
                  <p key={i} className="text-sm leading-relaxed text-[#d1d5db]">
                    {para}
                  </p>
                ))}
              </div>

              {c.analogy ? (
                <div className="card-surface flex items-start gap-3 p-5">
                  <Sparkles className="mt-0.5 h-5 w-5 shrink-0 text-[#facc15]" />
                  <div>
                    <div className="text-xs font-semibold uppercase tracking-wider text-[#facc15]">
                      Key Insight / Analogy
                    </div>
                    <p className="mt-1 text-sm leading-relaxed text-[#d1d5db]">{c.analogy}</p>
                  </div>
                </div>
              ) : null}

              {c.dry_run_steps && c.dry_run_steps.length > 0 ? (
                <VisualDryRunPlayer steps={c.dry_run_steps} />
              ) : null}

              {(c.edge_cases ?? []).length > 0 ? (
                <div className="card-surface space-y-2 p-5">
                  <div className="text-xs font-semibold uppercase tracking-wider text-rose-300">
                    Edge Cases to Check Every Time
                  </div>
                  <ul className="space-y-1 text-xs text-[#d1d5db]">
                    {c.edge_cases!.map((ec) => (
                      <li key={ec} className="flex items-start gap-2">
                        <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-rose-400" />
                        <span>{ec}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              ) : null}

              {(c.linked_problem_slugs ?? []).length > 0 ? (
                <div className="card-surface space-y-2.5 p-5">
                  <div className="text-xs font-semibold uppercase tracking-wider text-[#facc15]">
                    Linked Practice Problems
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {c.linked_problem_slugs!.map((pSlug) => (
                      <Link
                        key={pSlug}
                        to={`/practice/${pSlug}`}
                        className="inline-flex items-center gap-1.5 rounded-lg border border-[#facc15]/35 bg-[#facc15]/10 px-3 py-1.5 text-xs font-medium text-[#facc15] hover:bg-[#facc15]/20"
                      >
                        {pSlug} <ArrowRight className="h-3 w-3" />
                      </Link>
                    ))}
                  </div>
                </div>
              ) : null}

              {(c.syntax_variations ?? []).length > 0 ? (
                <div className="card-surface space-y-3 p-5">
                  <h3 className="text-sm font-semibold text-[#f4f4f6]">Syntax &amp; Key Patterns</h3>
                  <div className="grid gap-3 md:grid-cols-2">
                    {c.syntax_variations!.map((sv) => (
                      <div
                        key={sv.label}
                        className="overflow-hidden rounded-xl border border-[#262631] bg-[#0d0d12]"
                      >
                        <div className="border-b border-[#22222c] bg-[#16161d] px-3 py-1.5 text-[11px] font-medium text-[#9ca3af]">
                          {sv.label}
                        </div>
                        <pre className="overflow-x-auto p-3.5 font-mono text-xs leading-relaxed text-[#e5e7eb]">
                          {sv.code}
                        </pre>
                      </div>
                    ))}
                  </div>
                </div>
              ) : null}

              {(c.tables ?? []).map((tbl) => (
                <div key={tbl.title} className="card-surface overflow-x-auto p-5">
                  <h3 className="mb-3 text-sm font-semibold text-[#f4f4f6]">{tbl.title}</h3>
                  <table className="w-full text-left text-xs">
                    <thead className="border-b border-[#262631] text-[#facc15]">
                      <tr>
                        {tbl.headers.map((h) => (
                          <th key={h} className="px-3 py-2 font-semibold">
                            {h}
                          </th>
                        ))}
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#1e1e27]">
                      {tbl.rows.map((row, rIdx) => (
                        <tr key={rIdx} className="hover:bg-[#16161d]">
                          {row.map((cell, cIdx) => (
                            <td
                              key={cIdx}
                              className={`px-3 py-2 ${
                                cIdx === 0 ? "font-mono text-[#f4f4f6]" : "text-[#d1d5db]"
                              }`}
                            >
                              {cell}
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ))}

              {(c.official_links ?? []).length > 0 ? (
                <div className="card-surface p-5">
                  <h3 className="mb-2.5 text-xs font-semibold uppercase tracking-wider text-[#9ca3af]">
                    Official Python 3 Documentation
                  </h3>
                  <div className="flex flex-wrap gap-2">
                    {c.official_links!.map((lnk) => (
                      <a
                        key={lnk.url}
                        href={lnk.url}
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs text-[#facc15] hover:border-[#facc15]/50"
                      >
                        {lnk.label} <ExternalLink className="h-3 w-3" />
                      </a>
                    ))}
                  </div>
                </div>
              ) : null}

              <div className="flex flex-wrap items-center justify-between gap-3">
                <button
                  onClick={() => markStep("concept")}
                  className="inline-flex items-center gap-2 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-4 py-2 text-xs font-semibold text-[#f4f4f6] hover:border-[#facc15]/40 hover:text-[#facc15]"
                >
                  <CheckCircle2 className="h-4 w-4" /> Mark Concept Read
                </button>
                <button
                  onClick={goNextStage}
                  className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-4 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                >
                  Next: Code Demos <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          ) : null}

          {/* STAGE B: DEMOS */}
          {stage === "demos" ? (
            <div className="space-y-5">
              {c.comparison ? (
                <div className="card-surface space-y-4 p-5">
                  <div className="text-xs font-semibold uppercase tracking-wider text-[#facc15]">
                    Brute Force vs Optimized Python
                  </div>
                  <div className="grid gap-3 lg:grid-cols-2">
                    <div className="overflow-hidden rounded-xl border border-[#2e2e3b] bg-[#0d0d12]">
                      <div className="flex items-center justify-between border-b border-[#22222c] bg-[#16161d] px-3 py-1.5 text-[11px]">
                        <span className="font-semibold text-[#d1d5db]">Brute Force</span>
                        <span className="font-mono text-[#9ca3af]">
                          {c.comparison.brute_force.time} | {c.comparison.brute_force.space}
                        </span>
                      </div>
                      <pre className="overflow-x-auto p-3.5 font-mono text-xs leading-relaxed text-[#d1d5db]">
                        {c.comparison.brute_force.code}
                      </pre>
                    </div>
                    <div className="overflow-hidden rounded-xl border border-[#facc15]/35 bg-[#0d0d12]">
                      <div className="flex items-center justify-between border-b border-[#facc15]/20 bg-[#facc15]/10 px-3 py-1.5 text-[11px]">
                        <span className="font-semibold text-[#facc15]">Optimal</span>
                        <span className="font-mono text-[#facc15]">
                          {c.comparison.optimal.time} | {c.comparison.optimal.space}
                        </span>
                      </div>
                      <pre className="overflow-x-auto p-3.5 font-mono text-xs leading-relaxed text-[#f4f4f6]">
                        {c.comparison.optimal.code}
                      </pre>
                    </div>
                  </div>
                  {c.comparison.key_insight ? (
                    <p className="text-xs text-[#9ca3af]">
                      <strong className="text-[#facc15]">Key optimization:</strong>{" "}
                      {c.comparison.key_insight}
                    </p>
                  ) : null}
                </div>
              ) : null}

              {(c.demos ?? []).length === 0 ? (
                <div className="card-surface p-5 text-xs text-[#9ca3af]">
                  This reference unit uses tables/links directly — continue to Guided Practice or
                  Assessment.
                </div>
              ) : (
                c.demos!.map((demo) => (
                  <div key={demo.title} className="card-surface space-y-4 p-5">
                    <div className="flex items-center justify-between gap-2">
                      <h2 className="text-sm font-semibold text-[#f4f4f6]">{demo.title}</h2>
                      <Link
                        to="/playground"
                        state={{ code: demo.code, title: `${demo.title}.py` }}
                        className="inline-flex items-center gap-1 rounded-lg border border-[#facc15]/35 bg-[#facc15]/10 px-2.5 py-1 text-[11px] font-semibold text-[#facc15] hover:bg-[#facc15]/20"
                      >
                        <Play className="h-3 w-3" /> Run in Playground
                      </Link>
                    </div>
                    <div className="overflow-hidden rounded-xl border border-[#262631] bg-[#0d0d12]">
                      <div className="border-b border-[#22222c] bg-[#16161d] px-3 py-1.5 text-[11px] font-mono text-[#9ca3af]">
                        example.py
                      </div>
                      <pre className="overflow-x-auto p-4 font-mono text-xs leading-relaxed text-[#e5e7eb]">
                        {demo.code}
                      </pre>
                    </div>

                    <div className="rounded-xl border border-emerald-500/25 bg-emerald-500/8 p-3.5">
                      <div className="text-[11px] font-semibold uppercase tracking-wider text-emerald-300">
                        Expected Output
                      </div>
                      <pre className="mt-1 overflow-x-auto font-mono text-xs text-emerald-200">
                        {demo.expected_output}
                      </pre>
                    </div>

                    {demo.line_by_line.length > 0 ? (
                      <div className="space-y-2">
                        <div className="text-xs font-semibold uppercase tracking-wider text-[#9ca3af]">
                          Line-by-Line Walkthrough
                        </div>
                        {demo.line_by_line.map((item, i) => (
                          <div
                            key={i}
                            className="flex flex-col gap-1 rounded-lg border border-[#262631] bg-[#16161d] px-3.5 py-2.5 text-xs sm:flex-row sm:items-center sm:gap-3"
                          >
                            <code className="shrink-0 rounded bg-[#0d0d12] px-2 py-0.5 text-[#facc15]">
                              {item.line}
                            </code>
                            <span className="text-[#d1d5db]">{item.explanation}</span>
                          </div>
                        ))}
                      </div>
                    ) : null}

                    {demo.trace && demo.trace.length > 0 ? (
                      <div className="space-y-1.5">
                        <div className="text-xs font-semibold uppercase tracking-wider text-[#9ca3af]">
                          Intermediate State Trace
                        </div>
                        <div className="flex flex-wrap gap-2">
                          {demo.trace.map((step, idx) => (
                            <span
                              key={idx}
                              className="rounded-lg border border-[#2e2e3b] bg-[#1a1a22] px-2.5 py-1 font-mono text-[11px] text-[#f4f4f6]"
                            >
                              {idx + 1}. {step}
                            </span>
                          ))}
                        </div>
                      </div>
                    ) : null}
                  </div>
                ))
              )}

              {(c.common_mistakes ?? []).length > 0 ? (
                <div className="space-y-3">
                  <h3 className="text-sm font-semibold text-[#f4f4f6]">
                    Common Mistakes: Wrong vs Right
                  </h3>
                  {c.common_mistakes!.map((m) => (
                    <div key={m.title} className="card-surface space-y-3 p-5">
                      <div className="text-sm font-semibold text-rose-300">{m.title}</div>
                      <div className="grid gap-3 md:grid-cols-2">
                        <div className="overflow-hidden rounded-xl border border-rose-500/30 bg-rose-500/5">
                          <div className="border-b border-rose-500/20 px-3 py-1 text-[11px] font-semibold text-rose-300">
                            Wrong
                          </div>
                          <pre className="overflow-x-auto p-3 font-mono text-xs text-rose-100">
                            {m.wrong}
                          </pre>
                        </div>
                        <div className="overflow-hidden rounded-xl border border-emerald-500/30 bg-emerald-500/5">
                          <div className="border-b border-emerald-500/20 px-3 py-1 text-[11px] font-semibold text-emerald-300">
                            Right
                          </div>
                          <pre className="overflow-x-auto p-3 font-mono text-xs text-emerald-100">
                            {m.right}
                          </pre>
                        </div>
                      </div>
                      <p className="text-xs text-[#d1d5db]">{m.explanation}</p>
                    </div>
                  ))}
                </div>
              ) : null}

              <div className="flex flex-wrap items-center justify-between gap-3">
                <button
                  onClick={() => markStep("demos")}
                  className="inline-flex items-center gap-2 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-4 py-2 text-xs font-semibold text-[#f4f4f6] hover:border-[#facc15]/40 hover:text-[#facc15]"
                >
                  <CheckCircle2 className="h-4 w-4" /> Mark Demos Studied
                </button>
                <button
                  onClick={goNextStage}
                  className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-4 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                >
                  Next: Guided Practice <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          ) : null}

          {/* STAGE C: GUIDED PRACTICE */}
          {stage === "guided" ? (
            <div className="space-y-4">
              {(c.guided_exercises ?? []).length === 0 ? (
                <div className="card-surface p-5 text-xs text-[#9ca3af]">
                  No guided drill for this reference unit. Proceed to Independent Practice or
                  Assessment.
                </div>
              ) : (
                c.guided_exercises!.map((ex) => {
                  const shown = revealedHints[ex.id] ?? 0;
                  const showSol = !!revealedSolutions[ex.id];
                  return (
                    <div key={ex.id} className="card-surface space-y-4 p-5">
                      <div className="flex items-center justify-between gap-2">
                        <span className="rounded bg-[#facc15]/15 px-2 py-0.5 text-[11px] font-semibold capitalize text-[#facc15]">
                          {ex.difficulty}
                        </span>
                        <span className="text-[11px] text-[#6b7280]">
                          Pyodide live runner connects in Milestone 4
                        </span>
                      </div>
                      <p className="text-sm font-medium text-[#f4f4f6]">{ex.prompt}</p>
                      <textarea
                        rows={5}
                        value={draftCode[ex.id] ?? ex.starter_code}
                        onChange={(e) => setDraftCode({ ...draftCode, [ex.id]: e.target.value })}
                        className="w-full rounded-xl border border-[#262631] bg-[#0d0d12] p-3 font-mono text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
                      />

                      {shown > 0 ? (
                        <div className="space-y-2">
                          {ex.hints.slice(0, shown).map((h, i) => (
                            <div
                              key={i}
                              className="rounded-lg border border-amber-500/25 bg-amber-500/8 px-3 py-2 text-xs text-amber-200"
                            >
                              <strong>Hint {i + 1}:</strong> {h}
                            </div>
                          ))}
                        </div>
                      ) : null}

                      {showSol ? (
                        <pre className="overflow-x-auto rounded-xl border border-emerald-500/25 bg-[#0d0d12] p-3 font-mono text-xs text-emerald-200">
                          {ex.solution}
                        </pre>
                      ) : null}

                      <div className="flex flex-wrap items-center gap-2">
                        {shown < ex.hints.length ? (
                          <button
                            onClick={() => revealNextHint(ex.id, ex.hints.length)}
                            className="inline-flex items-center gap-1.5 rounded-lg border border-amber-500/40 bg-amber-500/10 px-3 py-1.5 text-xs font-medium text-amber-200 hover:bg-amber-500/20"
                          >
                            <Lightbulb className="h-3.5 w-3.5" /> Show Hint ({shown}/
                            {ex.hints.length})
                          </button>
                        ) : null}
                        <button
                          onClick={() =>
                            setRevealedSolutions({ ...revealedSolutions, [ex.id]: !showSol })
                          }
                          className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs font-medium text-[#d1d5db] hover:border-[#facc15]/40"
                        >
                          {showSol ? (
                            <>
                              <EyeOff className="h-3.5 w-3.5" /> Hide Solution
                            </>
                          ) : (
                            <>
                              <Eye className="h-3.5 w-3.5" /> Compare Solution
                            </>
                          )}
                        </button>
                      </div>
                    </div>
                  );
                })
              )}

              <div className="flex flex-wrap items-center justify-between gap-3">
                <button
                  onClick={() => markStep("guided")}
                  className="inline-flex items-center gap-2 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-4 py-2 text-xs font-semibold text-[#f4f4f6] hover:border-[#facc15]/40 hover:text-[#facc15]"
                >
                  <CheckCircle2 className="h-4 w-4" /> Complete Guided Practice
                </button>
                <button
                  onClick={goNextStage}
                  className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-4 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                >
                  Next: Independent Practice <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          ) : null}

          {/* STAGE D: INDEPENDENT PRACTICE */}
          {stage === "independent" ? (
            <div className="space-y-4">
              {(c.independent_exercises ?? []).length === 0 ? (
                <div className="card-surface p-5 text-xs text-[#9ca3af]">
                  No coding exercise required for this unit. Proceed directly to Assessment!
                </div>
              ) : (
                c.independent_exercises!.map((ex) => {
                  const showSol = !!revealedSolutions[ex.id];
                  return (
                    <div key={ex.id} className="card-surface space-y-4 p-5">
                      <div className="flex items-center justify-between">
                        <span className="rounded bg-[#facc15]/15 px-2 py-0.5 text-[11px] font-semibold capitalize text-[#facc15]">
                          {ex.difficulty}
                        </span>
                        <span className="text-[11px] text-[#9ca3af]">Check: {ex.test_hint}</span>
                      </div>
                      <p className="text-sm font-medium text-[#f4f4f6]">{ex.prompt}</p>
                      <textarea
                        rows={5}
                        value={draftCode[ex.id] ?? ex.starter_code}
                        onChange={(e) => setDraftCode({ ...draftCode, [ex.id]: e.target.value })}
                        className="w-full rounded-xl border border-[#262631] bg-[#0d0d12] p-3 font-mono text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
                      />
                      {showSol ? (
                        <pre className="overflow-x-auto rounded-xl border border-emerald-500/25 bg-[#0d0d12] p-3 font-mono text-xs text-emerald-200">
                          {ex.solution}
                        </pre>
                      ) : null}
                      <div className="flex flex-wrap items-center gap-2">
                        <button
                          onClick={() => markStep("independent", { independent_solve_delta: 1 })}
                          className="inline-flex items-center gap-1.5 rounded-lg bg-emerald-500/15 border border-emerald-500/35 px-3 py-1.5 text-xs font-semibold text-emerald-300 hover:bg-emerald-500/25"
                        >
                          <CheckCircle2 className="h-3.5 w-3.5" /> Record Independent Solve
                        </button>
                        <button
                          onClick={() =>
                            setRevealedSolutions({ ...revealedSolutions, [ex.id]: !showSol })
                          }
                          className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs font-medium text-[#d1d5db] hover:border-[#facc15]/40"
                        >
                          {showSol ? "Hide Reference Solution" : "View Reference Solution"}
                        </button>
                      </div>
                    </div>
                  );
                })
              )}

              <div className="flex justify-end">
                <button
                  onClick={goNextStage}
                  className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-4 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                >
                  Next: Mastery Assessment <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          ) : null}

          {/* STAGE E: MASTERY ASSESSMENT */}
          {stage === "assessment" ? (
            <div className="space-y-4">
              <div className="card-surface p-4 text-xs text-[#9ca3af]">
                Graded server-side. Score <strong>≥ 80%</strong>{" "}
                {topic.requires_coding_evidence ? "+ 1 independent solve " : ""}to earn{" "}
                <strong className="text-[#facc15]">MASTERED</strong> status. Wrong answers are
                logged automatically to your Revision Centre.
              </div>

              {(c.assessment_items ?? []).map((q, qIdx) => {
                const result = assessResult?.results.find((r) => r.id === q.id);
                return (
                  <div key={q.id} className="card-surface space-y-3 p-5">
                    <div className="flex items-center gap-2 text-[11px]">
                      <span className="font-mono text-[#facc15]">Q{qIdx + 1}</span>
                      <span className="rounded bg-[#1e1e27] px-2 py-0.5 capitalize text-[#9ca3af]">
                        {q.type}
                      </span>
                    </div>
                    <pre className="whitespace-pre-wrap font-sans text-sm font-medium leading-relaxed text-[#f4f4f6]">
                      {q.prompt}
                    </pre>
                    <div className="space-y-2">
                      {q.options.map((opt, oIdx) => {
                        const selected = answers[q.id] === oIdx;
                        let style =
                          "border-[#262631] bg-[#16161d] text-[#d1d5db] hover:border-[#363646]";
                        if (result) {
                          if (oIdx === result.correct_index) {
                            style = "border-emerald-500/50 bg-emerald-500/12 text-emerald-200";
                          } else if (selected && !result.is_correct) {
                            style = "border-rose-500/50 bg-rose-500/12 text-rose-200";
                          }
                        } else if (selected) {
                          style = "border-[#facc15] bg-[#facc15]/12 text-[#facc15]";
                        }
                        return (
                          <button
                            key={oIdx}
                            onClick={() => setAnswers({ ...answers, [q.id]: oIdx })}
                            className={`flex w-full items-center justify-between rounded-xl border px-4 py-2.5 text-left text-xs transition ${style}`}
                          >
                            <span>{opt}</span>
                            {result && oIdx === result.correct_index ? (
                              <CheckCircle2 className="h-4 w-4 shrink-0 text-emerald-300" />
                            ) : result && selected && !result.is_correct ? (
                              <XCircle className="h-4 w-4 shrink-0 text-rose-300" />
                            ) : null}
                          </button>
                        );
                      })}
                    </div>
                    {result ? (
                      <div className="rounded-lg border border-[#262631] bg-[#101015] px-3 py-2 text-xs text-[#9ca3af]">
                        <strong className={result.is_correct ? "text-emerald-300" : "text-rose-300"}>
                          {result.is_correct ? "Correct:" : "Explanation:"}
                        </strong>{" "}
                        {result.explanation}
                      </div>
                    ) : null}
                  </div>
                );
              })}

              <div className="flex flex-wrap items-center justify-between gap-3">
                <button
                  disabled={submitting || (c.assessment_items ?? []).length === 0}
                  onClick={submitAssessment}
                  className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-5 py-2.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308] disabled:opacity-50"
                >
                  {submitting ? "Grading..." : "Submit Mastery Assessment"}
                </button>
                {assessResult ? (
                  <span className="text-sm font-semibold text-[#f4f4f6]">
                    Score:{" "}
                    <span className={assessResult.passed ? "text-[#facc15]" : "text-rose-300"}>
                      {assessResult.score_percent}% ({assessResult.correct_count}/
                      {assessResult.total_count})
                    </span>
                  </span>
                ) : null}
              </div>
            </div>
          ) : null}

          {/* STAGE F: COMPLETION */}
          {stage === "completion" ? (
            <div className="card-surface space-y-5 p-6">
              <div className="flex items-center justify-between gap-4">
                <div>
                  <h2 className="text-lg font-bold text-[#f4f4f6]">Evidence-Gated Mastery Check</h2>
                  <p className="mt-1 text-xs text-[#9ca3af]">
                    Opening a page never marks it complete. Earn Mastered status with real
                    assessment and practice evidence.
                  </p>
                </div>
                <MasteryBadge status={topic.progress.status} />
              </div>

              <div className="grid gap-3 sm:grid-cols-3">
                <div className="rounded-xl border border-[#262631] bg-[#16161d] p-4">
                  <div className="text-[11px] text-[#9ca3af]">Best Assessment Score</div>
                  <div className="mt-1 text-xl font-bold text-[#f4f4f6]">
                    {topic.progress.best_assessment_score !== null
                      ? `${topic.progress.best_assessment_score}%`
                      : "—"}
                  </div>
                  <div className="mt-1 text-[10px] text-[#6b7280]">Required: ≥ 80%</div>
                </div>
                <div className="rounded-xl border border-[#262631] bg-[#16161d] p-4">
                  <div className="text-[11px] text-[#9ca3af]">Independent Solves</div>
                  <div className="mt-1 text-xl font-bold text-[#f4f4f6]">
                    {topic.progress.independent_solves}
                  </div>
                  <div className="mt-1 text-[10px] text-[#6b7280]">
                    Required: {topic.requires_coding_evidence ? "≥ 1" : "Optional"}
                  </div>
                </div>
                <div className="rounded-xl border border-[#262631] bg-[#16161d] p-4">
                  <div className="text-[11px] text-[#9ca3af]">Hints / Failed Attempts</div>
                  <div className="mt-1 text-xl font-bold text-[#f4f4f6]">
                    {topic.progress.hints_used} / {topic.progress.failed_attempts}
                  </div>
                </div>
              </div>

              {blockers.length > 0 && topic.progress.status !== "MASTERED" ? (
                <div className="space-y-1.5 rounded-xl border border-amber-500/30 bg-amber-500/8 p-4 text-xs text-amber-200">
                  <div className="flex items-center gap-1.5 font-semibold">
                    <Lock className="h-3.5 w-3.5" /> Remaining requirements for MASTERED:
                  </div>
                  <ul className="list-disc pl-5">
                    {blockers.map((b) => (
                      <li key={b}>{b}</li>
                    ))}
                  </ul>
                </div>
              ) : null}

              <div className="flex flex-wrap items-center gap-3">
                <button
                  onClick={() => markStep("completion", { request_mastery: true })}
                  className="inline-flex items-center gap-2 rounded-xl bg-[#facc15] px-5 py-2.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
                >
                  <Trophy className="h-4 w-4" /> Request Mastered Verification
                </button>
                <Link
                  to={`/modules/${topic.module_slug}`}
                  className="rounded-xl border border-[#2e2e3b] bg-[#16161d] px-4 py-2.5 text-xs font-medium text-[#d1d5db] hover:border-[#facc15]/40"
                >
                  Return to Chapter Overview
                </Link>
              </div>
            </div>
          ) : null}
        </div>
      )}
    </div>
  );
}
