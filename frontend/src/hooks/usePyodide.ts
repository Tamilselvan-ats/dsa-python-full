import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../api/client";

export type PyodideStatus = "idle" | "loading" | "ready" | "running" | "error";

export interface RunResult {
  ok: boolean;
  stdout: string;
  stderr: string;
  error: string | null;
  executionMs: number;
  timedOut?: boolean;
}

export interface TestCaseResult {
  index: number;
  hidden: boolean;
  passed: boolean;
  input: Record<string, unknown> | null;
  expected: unknown;
  actual: unknown;
  error: string | null;
}

export interface TestRunResult {
  ok: boolean;
  stdout: string;
  error: string | null;
  results: TestCaseResult[];
  passedCount: number;
  totalCount: number;
  executionMs: number;
  timedOut?: boolean;
}

export function usePyodide() {
  const workerRef = useRef<Worker | null>(null);
  const timeoutMsRef = useRef<number>(5000);
  const counterRef = useRef<number>(0);
  const pendingRef = useRef<
    Map<
      number,
      {
        resolve: (val: unknown) => void;
        timer: number;
      }
    >
  >(new Map());

  const [status, setStatus] = useState<PyodideStatus>("idle");
  const [statusMsg, setStatusMsg] = useState<string>("Python runtime loads on first run");

  useEffect(() => {
    api
      .settings()
      .then((s) => {
        if (s.pyodide_timeout_ms) timeoutMsRef.current = s.pyodide_timeout_ms;
      })
      .catch(() => {});
  }, []);

  const destroyWorker = useCallback(() => {
    if (workerRef.current) {
      workerRef.current.terminate();
      workerRef.current = null;
    }
    for (const [, entry] of pendingRef.current) {
      window.clearTimeout(entry.timer);
    }
    pendingRef.current.clear();
  }, []);

  const ensureWorker = useCallback(() => {
    if (workerRef.current) return workerRef.current;
    const worker = new Worker("/pyodide.worker.js");
    worker.onmessage = (event) => {
      const msg = event.data;
      if (msg.type === "status") {
        setStatus(msg.status === "ready" ? "ready" : "loading");
        setStatusMsg(msg.message || "");
        return;
      }
      const entry = pendingRef.current.get(msg.id);
      if (entry) {
        window.clearTimeout(entry.timer);
        pendingRef.current.delete(msg.id);
        setStatus("ready");
        setStatusMsg("Pyodide ready");
        entry.resolve(msg);
      }
    };
    worker.onerror = (err) => {
      setStatus("error");
      setStatusMsg(err.message || "Worker error");
    };
    workerRef.current = worker;
    return worker;
  }, []);

  useEffect(() => destroyWorker, [destroyWorker]);

  const runCode = useCallback(
    (code: string, stdin = ""): Promise<RunResult> => {
      const worker = ensureWorker();
      const id = ++counterRef.current;
      const limitMs = timeoutMsRef.current;
      setStatus("running");
      setStatusMsg(`Executing (timeout ${limitMs}ms)...`);

      return new Promise<RunResult>((resolve) => {
        // Generous extra budget when Pyodide itself hasn't finished initial download yet
        const effectiveTimeout = status === "idle" ? Math.max(limitMs, 25000) : limitMs;
        const timer = window.setTimeout(() => {
          pendingRef.current.delete(id);
          destroyWorker();
          setStatus("idle");
          setStatusMsg("Worker restarted after timeout");
          resolve({
            ok: false,
            stdout: "",
            stderr: "",
            error: `Execution timed out after ${effectiveTimeout}ms. Possible infinite loop — isolated Web Worker was terminated safely.`,
            executionMs: effectiveTimeout,
            timedOut: true,
          });
        }, effectiveTimeout);

        pendingRef.current.set(id, {
          timer,
          resolve: (raw) => resolve(raw as RunResult),
        });
        worker.postMessage({ id, mode: "run", code, stdin });
      });
    },
    [ensureWorker, destroyWorker, status]
  );

  const runTests = useCallback(
    (
      code: string,
      testCases: Array<{ input: Record<string, unknown>; expected: unknown; hidden?: boolean }>
    ): Promise<TestRunResult> => {
      const worker = ensureWorker();
      const id = ++counterRef.current;
      const limitMs = timeoutMsRef.current;
      setStatus("running");
      setStatusMsg(`Running ${testCases.length} tests...`);

      return new Promise<TestRunResult>((resolve) => {
        const effectiveTimeout = status === "idle" ? Math.max(limitMs, 25000) : limitMs;
        const timer = window.setTimeout(() => {
          pendingRef.current.delete(id);
          destroyWorker();
          setStatus("idle");
          setStatusMsg("Worker restarted after timeout");
          resolve({
            ok: false,
            stdout: "",
            error: `Test run timed out after ${effectiveTimeout}ms. Isolated Web Worker terminated safely.`,
            results: [],
            passedCount: 0,
            totalCount: testCases.length,
            executionMs: effectiveTimeout,
            timedOut: true,
          });
        }, effectiveTimeout);

        pendingRef.current.set(id, {
          timer,
          resolve: (raw) => resolve(raw as TestRunResult),
        });
        worker.postMessage({ id, mode: "test", code, testCases });
      });
    },
    [ensureWorker, destroyWorker, status]
  );

  return {
    status,
    statusMsg,
    timeoutMs: timeoutMsRef.current,
    runCode,
    runTests,
    resetRuntime: destroyWorker,
  };
}
