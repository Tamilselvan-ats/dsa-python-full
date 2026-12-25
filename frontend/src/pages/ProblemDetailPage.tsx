import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  ArrowLeft,
  CheckCircle2,
  Clock,
  ExternalLink,
  Eye,
  Lightbulb,
  Play,
  RotateCcw,
  Save,
  Send,
  XCircle,
} from "lucide-react";
import { api } from "../api/client";
import type { ProblemDetail, ProblemSolutions, SubmissionRecord } from "../types";
import { ErrorBanner, LoadingState } from "../components/UI";
import { CodeEditor } from "../components/CodeEditor";
import { usePyodide, type TestRunResult } from "../hooks/usePyodide";

export function ProblemDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const [problem, setProblem] = useState<ProblemDetail | null>(null);
  const [code, setCode] = useState("");
  const [note, setNote] = useState("");
  const [timeComp, setTimeComp] = useState("");
  const [spaceComp, setSpaceComp] = useState("");
  const [hintsShown, setHintsShown] = useState(0);
  const [solutions, setSolutions] = useState<ProblemSolutions | null>(null);
  const [submissions, setSubmissions] = useState<SubmissionRecord[]>([]);
  const [testRun, setTestRun] = useState<TestRunResult | null>(null);
  const [savedMsg, setSavedMsg] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const { status, statusMsg, runTests } = usePyodide();

  const load = () => {
    if (!slug) return;
    setError(null);
    setHintsShown(0);
    setSolutions(null);
    setTestRun(null);
    Promise.all([
      api.problemDetail(slug),
      api.problemNote(slug),
      api.problemSubmissions(slug),
    ])
      .then(([p, n, subs]) => {
        setProblem(p);
        setCode(p.starter_code);
        setNote(n.body);
        setSubmissions(subs);
      })
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, [slug]);

  const handleRunSamples = async () => {
    if (!problem) return;
    const res = await runTests(code, problem.test_cases);
    setTestRun(res);
  };

  const handleSubmitAll = async () => {
    if (!problem || !slug) return;
    setError(null);
    try {
      const bundle = await api.problemTestBundle(slug);
      const res = await runTests(code, bundle.test_cases);
      setTestRun(res);

      const firstFail = res.results.find((r) => !r.passed);
      const failSummary = res.error
        ? res.error.split("\n").slice(-2).join(" ")
        : firstFail
        ? `Case #${firstFail.index}: ${firstFail.error}`
        : null;

      const saved = await api.submitProblem(slug, {
        code,
        passed_count: res.passedCount,
        total_count: res.totalCount,
        failed_case_summary: failSummary,
        execution_ms: res.executionMs,
        used_hint: hintsShown > 0,
        hints_count: hintsShown,
        submitted_time_complexity: timeComp || null,
        submitted_space_complexity: spaceComp || null,
      });
      setSubmissions((prev) => [saved, ...prev]);
      setProblem({
        ...problem,
        attempted: true,
        solved: problem.solved || saved.is_accepted,
      });
      setSavedMsg(
        saved.is_accepted
          ? "Accepted! Recorded in progress, streak, and revision schedule."
          : "Attempt saved & failed case logged for targeted revision."
      );
      setTimeout(() => setSavedMsg(null), 4000);
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const revealSolutions = async () => {
    if (!slug) return;
    const data = await api.problemSolutions(slug);
    setSolutions(data);
  };

  const handleSaveNote = async () => {
    if (!slug) return;
    await api.saveProblemNote(slug, note);
    setSavedMsg("Notes saved to SQLite.");
    setTimeout(() => setSavedMsg(null), 2500);
  };

  if (error) return <ErrorBanner message={error} onRetry={load} />;
  if (!problem) return <LoadingState label="Loading problem workspace..." />;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <Link
          to="/practice"
          className="inline-flex items-center gap-1.5 text-xs font-medium text-[#9ca3af] hover:text-[#facc15]"
        >
          <ArrowLeft className="h-3.5 w-3.5" /> Back to Practice Arena
        </Link>
        <div className="flex items-center gap-3 text-xs">
          <span className="text-[#6b7280]">{statusMsg}</span>
          {problem.linked_module_slug ? (
            <Link
              to={`/modules/${problem.linked_module_slug}`}
              className="font-medium text-[#facc15] hover:underline"
            >
              Linked DSA Module →
            </Link>
          ) : null}
        </div>
      </div>

      {savedMsg ? (
        <div className="rounded-xl border border-[#facc15]/30 bg-[#facc15]/10 px-4 py-2.5 text-xs font-medium text-[#facc15]">
          {savedMsg}
        </div>
      ) : null}

      <div className="grid gap-5 lg:grid-cols-2">
        {/* Left: Specification */}
        <div className="space-y-4">
          <div className="card-surface space-y-3 p-5">
            <div className="flex flex-wrap items-center gap-2">
              <span className="rounded-full border border-[#facc15]/30 bg-[#facc15]/10 px-2.5 py-0.5 text-[11px] font-semibold capitalize text-[#facc15]">
                {problem.difficulty}
              </span>
              {problem.solved ? (
                <span className="rounded-full border border-emerald-500/30 bg-emerald-500/12 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-300">
                  Solved
                </span>
              ) : null}
              {problem.pattern_tags.map((t) => (
                <span
                  key={t}
                  className="rounded border border-[#2e2e3b] bg-[#16161d] px-2 py-0.5 font-mono text-[10px] text-[#9ca3af]"
                >
                  {t}
                </span>
              ))}
            </div>
            <h1 className="text-xl font-bold text-[#f4f4f6]">{problem.title}</h1>
            <p className="text-sm leading-relaxed text-[#d1d5db]">{problem.description}</p>
            <div className="grid gap-2 border-t border-[#22222c] pt-3 text-xs text-[#9ca3af]">
              <div>
                <strong className="text-[#f4f4f6]">Input:</strong> {problem.input_format}
              </div>
              <div>
                <strong className="text-[#f4f4f6]">Output:</strong> {problem.output_format}
              </div>
            </div>
          </div>

          <div className="card-surface space-y-3 p-5 text-xs">
            <div className="font-semibold uppercase tracking-wider text-[#9ca3af]">Examples</div>
            {problem.examples.map((ex, i) => (
              <div key={i} className="rounded-xl border border-[#262631] bg-[#0d0d12] p-3 font-mono">
                <div className="text-[#9ca3af]">Input: {ex.input}</div>
                <div className="mt-1 text-emerald-300">Output: {ex.output}</div>
                {ex.explanation ? (
                  <div className="mt-1 font-sans text-[#9ca3af]">{ex.explanation}</div>
                ) : null}
              </div>
            ))}
            <div className="pt-1">
              <strong className="text-[#f4f4f6]">Constraints:</strong>
              <ul className="mt-1 list-disc pl-5 text-[#9ca3af]">
                {problem.constraints.map((c) => (
                  <li key={c}>{c}</li>
                ))}
              </ul>
            </div>
          </div>

          {/* Progressive Hints */}
          <div className="card-surface space-y-3 p-5">
            <div className="flex items-center justify-between">
              <span className="flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-amber-300">
                <Lightbulb className="h-3.5 w-3.5" /> Progressive Hints ({hintsShown}/
                {problem.hints.length})
              </span>
              {hintsShown < problem.hints.length ? (
                <button
                  onClick={() => setHintsShown((h) => h + 1)}
                  className="rounded-lg border border-amber-500/40 bg-amber-500/10 px-2.5 py-1 text-[11px] font-medium text-amber-200 hover:bg-amber-500/20"
                >
                  Reveal Next Hint
                </button>
              ) : null}
            </div>
            {problem.hints.slice(0, hintsShown).map((h, i) => (
              <div
                key={i}
                className="rounded-lg border border-amber-500/20 bg-amber-500/5 px-3 py-2 text-xs text-amber-100"
              >
                <strong>Hint {i + 1}:</strong> {h}
              </div>
            ))}
          </div>

          {/* Edge Cases & External Links */}
          <div className="card-surface space-y-3 p-5 text-xs">
            <div>
              <div className="font-semibold uppercase tracking-wider text-rose-300">Edge Cases</div>
              <ul className="mt-1.5 list-disc space-y-1 pl-5 text-[#d1d5db]">
                {problem.edge_cases.map((ec) => (
                  <li key={ec}>{ec}</li>
                ))}
              </ul>
            </div>
            {problem.external_links.length > 0 ? (
              <div className="flex flex-wrap gap-2 border-t border-[#22222c] pt-3">
                {problem.external_links.map((lnk) => (
                  <a
                    key={lnk.url}
                    href={lnk.url}
                    target="_blank"
                    rel="noreferrer"
                    className="inline-flex items-center gap-1 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1 text-[#facc15] hover:border-[#facc15]/40"
                  >
                    {lnk.label} <ExternalLink className="h-3 w-3" />
                  </a>
                ))}
              </div>
            ) : null}
          </div>
        </div>

        {/* Right: Monaco Editor, Test Runner, Complexity & Notes */}
        <div className="space-y-4">
          <div className="card-surface space-y-3 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
              <span className="font-mono font-semibold text-[#facc15]">solution.py</span>
              <div className="flex flex-wrap items-center gap-2">
                <button
                  onClick={() => setCode(problem.starter_code)}
                  className="inline-flex items-center gap-1 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-2.5 py-1.5 text-[11px] text-[#9ca3af] hover:text-[#f4f4f6]"
                >
                  <RotateCcw className="h-3 w-3" /> Reset
                </button>
                <button
                  disabled={status === "running"}
                  onClick={handleRunSamples}
                  className="inline-flex items-center gap-1.5 rounded-lg border border-[#facc15]/40 bg-[#facc15]/10 px-3 py-1.5 text-xs font-semibold text-[#facc15] hover:bg-[#facc15]/20 disabled:opacity-50"
                >
                  <Play className="h-3.5 w-3.5" /> Run Samples
                </button>
                <button
                  disabled={status === "running"}
                  onClick={handleSubmitAll}
                  className="inline-flex items-center gap-1.5 rounded-lg bg-[#facc15] px-3.5 py-1.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308] disabled:opacity-50"
                >
                  <Send className="h-3.5 w-3.5" /> Submit All Tests
                </button>
              </div>
            </div>

            <CodeEditor value={code} onChange={setCode} height="320px" />

            <div className="grid gap-2 sm:grid-cols-2">
              <input
                type="text"
                value={timeComp}
                onChange={(e) => setTimeComp(e.target.value)}
                placeholder={`Time complexity (e.g. ${problem.time_complexity})`}
                className="rounded-lg border border-[#262631] bg-[#0d0d12] px-3 py-1.5 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
              />
              <input
                type="text"
                value={spaceComp}
                onChange={(e) => setSpaceComp(e.target.value)}
                placeholder={`Space complexity (e.g. ${problem.space_complexity})`}
                className="rounded-lg border border-[#262631] bg-[#0d0d12] px-3 py-1.5 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
              />
            </div>
          </div>

          {/* Test Results Panel */}
          {testRun ? (
            <div className="card-surface space-y-3 p-4 text-xs">
              <div className="flex items-center justify-between">
                <span
                  className={`font-semibold ${
                    testRun.ok ? "text-emerald-300" : "text-rose-300"
                  }`}
                >
                  {testRun.error
                    ? "Execution / Compile Error"
                    : `${testRun.passedCount} / ${testRun.totalCount} Tests Passed`}
                </span>
                <span className="inline-flex items-center gap-1 font-mono text-[#facc15]">
                  <Clock className="h-3 w-3" /> {testRun.executionMs} ms
                </span>
              </div>

              {testRun.error ? (
                <pre className="overflow-x-auto rounded-lg border border-rose-500/30 bg-[#0d0d12] p-3 font-mono text-rose-300">
                  {testRun.error}
                </pre>
              ) : (
                <div className="space-y-1.5">
                  {testRun.results.map((r) => (
                    <div
                      key={r.index}
                      className={`rounded-lg border px-3 py-2 font-mono ${
                        r.passed
                          ? "border-emerald-500/25 bg-emerald-500/5 text-emerald-200"
                          : "border-rose-500/30 bg-rose-500/8 text-rose-200"
                      }`}
                    >
                      <div className="flex items-center justify-between">
                        <span className="flex items-center gap-1.5">
                          {r.passed ? (
                            <CheckCircle2 className="h-3.5 w-3.5 text-emerald-300" />
                          ) : (
                            <XCircle className="h-3.5 w-3.5 text-rose-300" />
                          )}
                          Test #{r.index} {r.hidden ? "(Hidden)" : ""}
                        </span>
                        <span>{r.passed ? "PASS" : "FAIL"}</span>
                      </div>
                      {!r.hidden && !r.passed && r.error ? (
                        <div className="mt-1 text-[11px] text-rose-200">{r.error}</div>
                      ) : null}
                      {r.hidden && !r.passed ? (
                        <div className="mt-1 text-[11px] text-rose-200">{r.error}</div>
                      ) : null}
                    </div>
                  ))}
                </div>
              )}

              {testRun.stdout ? (
                <div className="rounded-lg border border-[#262631] bg-[#0d0d12] p-2.5 font-mono text-[#d1d5db]">
                  <div className="mb-1 text-[10px] uppercase text-[#6b7280]">stdout</div>
                  <pre className="whitespace-pre-wrap">{testRun.stdout}</pre>
                </div>
              ) : null}
            </div>
          ) : null}

          {/* Notes & Solution Comparison */}
          <div className="card-surface space-y-3 p-4">
            <div className="text-xs font-semibold uppercase tracking-wider text-[#9ca3af]">
              Personal Notes
            </div>
            <textarea
              rows={3}
              value={note}
              onChange={(e) => setNote(e.target.value)}
              placeholder="Record your brute-force idea, key insight, mistakes made..."
              className="w-full rounded-xl border border-[#262631] bg-[#0d0d12] p-3 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
            />
            <div className="flex flex-wrap items-center gap-2">
              <button
                onClick={handleSaveNote}
                className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs font-medium text-[#f4f4f6] hover:border-[#facc15]/40"
              >
                <Save className="h-3.5 w-3.5" /> Save Notes
              </button>
              <button
                onClick={() => (solutions ? setSolutions(null) : revealSolutions())}
                className="inline-flex items-center gap-1.5 rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs font-medium text-[#d1d5db] hover:border-[#facc15]/40"
              >
                <Eye className="h-3.5 w-3.5" />
                {solutions ? "Hide Solutions" : "Compare Brute Force & Optimal"}
              </button>
            </div>
          </div>

          {solutions ? (
            <div className="space-y-3">
              <div className="card-surface overflow-hidden">
                <div className="flex justify-between border-b border-[#22222c] bg-[#16161d] px-4 py-2 text-xs">
                  <span className="font-semibold text-[#d1d5db]">Brute Force</span>
                  <span className="font-mono text-[#9ca3af]">
                    {solutions.brute_force_solution.time} | {solutions.brute_force_solution.space}
                  </span>
                </div>
                <pre className="overflow-x-auto bg-[#0d0d12] p-3.5 font-mono text-xs text-[#d1d5db]">
                  {solutions.brute_force_solution.code}
                </pre>
              </div>
              <div className="card-surface overflow-hidden border-[#facc15]/30">
                <div className="flex justify-between border-b border-[#facc15]/20 bg-[#facc15]/10 px-4 py-2 text-xs">
                  <span className="font-semibold text-[#facc15]">Optimal Reference</span>
                  <span className="font-mono text-[#facc15]">
                    {solutions.optimal_solution.time} | {solutions.optimal_solution.space}
                  </span>
                </div>
                <pre className="overflow-x-auto bg-[#0d0d12] p-3.5 font-mono text-xs text-[#f4f4f6]">
                  {solutions.optimal_solution.code}
                </pre>
              </div>
            </div>
          ) : null}

          {/* Submission History */}
          {submissions.length > 0 ? (
            <div className="card-surface space-y-2 p-4 text-xs">
              <div className="font-semibold uppercase tracking-wider text-[#9ca3af]">
                Submission History ({submissions.length})
              </div>
              <div className="space-y-1.5">
                {submissions.slice(0, 6).map((s) => (
                  <div
                    key={s.id}
                    className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2"
                  >
                    <span className={s.is_accepted ? "font-semibold text-emerald-300" : "text-rose-300"}>
                      {s.is_accepted ? "Accepted" : "Failed"} ({s.passed_count}/{s.total_count})
                    </span>
                    <span className="text-[#9ca3af]">
                      {s.execution_ms ?? 0}ms • {s.used_hint ? `${s.hints_count} hint(s)` : "Independent"}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          ) : null}
        </div>
      </div>
    </div>
  );
}
