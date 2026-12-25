/* Isolated Pyodide Web Worker for browser-side Python execution.
 * Learner code NEVER executes on the FastAPI server.
 */

const PYODIDE_INDEX_URL = "https://cdn.jsdelivr.net/pyodide/v0.27.5/full/";
let pyodideReadyPromise = null;

async function ensurePyodide() {
  if (!pyodideReadyPromise) {
    self.postMessage({ type: "status", status: "loading", message: "Loading Python runtime (Pyodide)..." });
    importScripts(PYODIDE_INDEX_URL + "pyodide.js");
    pyodideReadyPromise = self.loadPyodide({ indexURL: PYODIDE_INDEX_URL }).then((py) => {
      self.postMessage({ type: "status", status: "ready", message: "Pyodide ready" });
      return py;
    });
  }
  return pyodideReadyPromise;
}

self.onmessage = async (event) => {
  const { id, mode, code, stdin = "", testCases = [] } = event.data || {};
  let py;
  try {
    py = await ensurePyodide();
  } catch (err) {
    self.postMessage({
      id,
      type: "result",
      ok: false,
      stdout: "",
      stderr: "",
      error: "Failed to load Pyodide runtime from CDN: " + String(err),
      executionMs: 0,
    });
    return;
  }

  const start = performance.now();

  if (mode === "run") {
    try {
      py.globals.set("__user_code__", code);
      py.globals.set("__user_stdin__", stdin);
      const raw = await py.runPythonAsync(`
import io, sys, json, traceback
_out = io.StringIO()
_err = io.StringIO()
_old_out, _old_err, _old_in = sys.stdout, sys.stderr, sys.stdin
sys.stdout = _out
sys.stderr = _err
sys.stdin = io.StringIO(__user_stdin__)
_exc = None
_ns = {"__name__": "__main__"}
try:
    exec(compile(__user_code__, "<playground.py>", "exec"), _ns)
except BaseException:
    _exc = traceback.format_exc()
finally:
    sys.stdout, sys.stderr, sys.stdin = _old_out, _old_err, _old_in
json.dumps({"stdout": _out.getvalue(), "stderr": _err.getvalue(), "error": _exc})
`);
      const parsed = JSON.parse(raw);
      const executionMs = Math.round((performance.now() - start) * 100) / 100;
      self.postMessage({
        id,
        type: "result",
        ok: !parsed.error,
        stdout: parsed.stdout,
        stderr: parsed.stderr,
        error: parsed.error,
        executionMs,
      });
    } catch (err) {
      self.postMessage({
        id,
        type: "result",
        ok: false,
        stdout: "",
        stderr: "",
        error: String(err),
        executionMs: Math.round((performance.now() - start) * 100) / 100,
      });
    }
    return;
  }

  if (mode === "test") {
    try {
      py.globals.set("__user_code__", code);
      py.globals.set("__test_cases_json__", JSON.stringify(testCases));
      const raw = await py.runPythonAsync(`
import io, sys, json, traceback, copy
_out = io.StringIO()
_old_out, _old_err = sys.stdout, sys.stderr
sys.stdout = _out
sys.stderr = io.StringIO()
_results = []
_compile_err = None
_ns = {}
try:
    exec(compile(__user_code__, "<solution.py>", "exec"), _ns)
    if "solve" not in _ns or not callable(_ns["solve"]):
        raise ValueError("Your code must define a callable function named solve(...).")
    _cases = json.loads(__test_cases_json__)
    for _idx, _tc in enumerate(_cases):
        _hidden = bool(_tc.get("hidden", False))
        try:
            _inp = copy.deepcopy(_tc["input"])
            _actual = _ns["solve"](**_inp)
            _expected = _tc["expected"]
            _passed = (_actual == _expected)
            _results.append({
                "index": _idx + 1,
                "hidden": _hidden,
                "passed": _passed,
                "input": None if _hidden else _tc["input"],
                "expected": None if _hidden else _expected,
                "actual": None if _hidden else _actual,
                "error": None if _passed else (f"Expected {_expected!r}, got {_actual!r}" if not _hidden else "Hidden test case failed"),
            })
        except BaseException as _e:
            _results.append({
                "index": _idx + 1,
                "hidden": _hidden,
                "passed": False,
                "input": None if _hidden else _tc["input"],
                "expected": None if _hidden else _tc["expected"],
                "actual": None,
                "error": (f"{type(_e).__name__}: {_e}" if not _hidden else f"Runtime error ({type(_e).__name__}) on hidden test"),
            })
except BaseException:
    _compile_err = traceback.format_exc()
finally:
    sys.stdout, sys.stderr = _old_out, _old_err
json.dumps({
    "stdout": _out.getvalue(),
    "compile_error": _compile_err,
    "results": _results,
    "passed_count": sum(1 for r in _results if r["passed"]),
    "total_count": len(_results),
})
`);
      const parsed = JSON.parse(raw);
      const executionMs = Math.round((performance.now() - start) * 100) / 100;
      self.postMessage({
        id,
        type: "test_result",
        ok: !parsed.compile_error && parsed.passed_count === parsed.total_count,
        stdout: parsed.stdout,
        error: parsed.compile_error,
        results: parsed.results,
        passedCount: parsed.passed_count,
        totalCount: parsed.total_count,
        executionMs,
      });
    } catch (err) {
      self.postMessage({
        id,
        type: "test_result",
        ok: false,
        stdout: "",
        error: String(err),
        results: [],
        passedCount: 0,
        totalCount: testCases.length,
        executionMs: Math.round((performance.now() - start) * 100) / 100,
      });
    }
  }
};
