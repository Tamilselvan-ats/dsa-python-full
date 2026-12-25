import { useEffect, useRef, useState } from "react";
import { CheckCircle2, Download, Shield, Upload, XCircle } from "lucide-react";
import { api } from "../api/client";
import type { AppSettings, TutorStatus } from "../types";
import { ErrorBanner, LoadingState } from "../components/UI";

export function SettingsPage() {
  const [form, setForm] = useState<AppSettings | null>(null);
  const [tutor, setTutor] = useState<TutorStatus | null>(null);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  const load = () => {
    setError(null);
    Promise.all([api.settings(), api.tutorStatus()])
      .then(([s, t]) => {
        setForm(s);
        setTutor(t);
      })
      .catch((err: Error) => setError(err.message));
  };

  useEffect(load, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!form) return;
    setSaving(true);
    setMessage(null);
    setError(null);
    try {
      const updated = await api.updateSettings(form);
      setForm(updated);
      const updatedTutor = await api.tutorStatus();
      setTutor(updatedTutor);
      setMessage("Settings saved to database.");
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setSaving(false);
    }
  };

  const handleExport = async () => {
    const backup = await api.exportBackup();
    const blob = new Blob([JSON.stringify(backup, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `coding-academy-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    setMessage("Backup exported.");
  };

  const handleImport = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const parsed = JSON.parse(await file.text()) as Record<string, unknown>;
      await api.importBackup(parsed);
      setMessage("Backup imported successfully.");
      load();
    } catch (err) {
      setError(`Import failed: ${(err as Error).message}`);
    } finally {
      if (fileRef.current) fileRef.current.value = "";
    }
  };

  if (error && !form) return <ErrorBanner message={error} onRetry={load} />;
  if (!form || !tutor) return <LoadingState label="Loading settings..." />;

  return (
    <div className="space-y-6">
      <div>
        <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
          Preferences &amp; Security
        </div>
        <h1 className="mt-1 text-2xl font-bold tracking-tight">Settings</h1>
        <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
          Configure your active learning track, daily targets, Pyodide timeout, and optional AI
          mentor provider. API secrets remain exclusively in the backend <code>.env</code> file.
        </p>
      </div>

      {error ? <ErrorBanner message={error} /> : null}
      {message ? (
        <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-3 text-xs font-medium text-emerald-300">
          {message}
        </div>
      ) : null}

      <form onSubmit={handleSave} className="space-y-6">
        <section className="card-surface space-y-4 p-5">
          <h2 className="text-sm font-semibold text-[#f4f4f6]">Learning &amp; Daily Targets</h2>
          <div className="grid gap-4 sm:grid-cols-2">
            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Active Track</span>
              <select
                value={form.active_track}
                onChange={(e) =>
                  setForm({
                    ...form,
                    active_track: e.target.value as AppSettings["active_track"],
                  })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              >
                <option value="python">Python Mastery Academy</option>
                <option value="dsa">DSA Academy</option>
                <option value="career">Career Preparation</option>
              </select>
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Primary Career Target</span>
              <input
                type="text"
                value={form.preferred_target_company}
                onChange={(e) => setForm({ ...form, preferred_target_company: e.target.value })}
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Daily Lesson Target</span>
              <input
                type="number"
                min={1}
                max={20}
                value={form.daily_lesson_target}
                onChange={(e) =>
                  setForm({ ...form, daily_lesson_target: Number(e.target.value) })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Daily Problem Target</span>
              <input
                type="number"
                min={1}
                max={50}
                value={form.daily_problem_target}
                onChange={(e) =>
                  setForm({ ...form, daily_problem_target: Number(e.target.value) })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Daily Study Minutes</span>
              <input
                type="number"
                min={10}
                max={600}
                value={form.daily_minutes_target}
                onChange={(e) =>
                  setForm({ ...form, daily_minutes_target: Number(e.target.value) })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Pyodide Timeout (ms)</span>
              <input
                type="number"
                min={1000}
                max={30000}
                step={500}
                value={form.pyodide_timeout_ms}
                onChange={(e) =>
                  setForm({ ...form, pyodide_timeout_ms: Number(e.target.value) })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            </label>
          </div>
        </section>

        <section className="card-surface space-y-4 p-5">
          <div className="flex items-center gap-2">
            <Shield className="h-4 w-4 text-[#facc15]" />
            <h2 className="text-sm font-semibold text-[#f4f4f6]">
              Optional AI Provider Configuration (No Keys in Browser)
            </h2>
          </div>

          <div className="grid gap-4 sm:grid-cols-3">
            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Provider</span>
              <select
                value={form.ai_provider}
                onChange={(e) =>
                  setForm({ ...form, ai_provider: e.target.value as AppSettings["ai_provider"] })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              >
                {tutor.providers.map((p) => (
                  <option key={p.id} value={p.id}>
                    {p.label}
                  </option>
                ))}
              </select>
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Model Name</span>
              <input
                type="text"
                value={form.ai_model}
                onChange={(e) => setForm({ ...form, ai_model: e.target.value })}
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            </label>

            <label className="block space-y-1.5 text-xs">
              <span className="text-[#9ca3af]">Mentor Strictness</span>
              <select
                value={form.mentor_strictness}
                onChange={(e) =>
                  setForm({
                    ...form,
                    mentor_strictness: e.target.value as AppSettings["mentor_strictness"],
                  })
                }
                className="w-full rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-2 text-sm text-[#f4f4f6] outline-none focus:border-[#facc15]"
              >
                <option value="gentle">Gentle</option>
                <option value="balanced">Balanced</option>
                <option value="strict">Strict Coach</option>
              </select>
            </label>
          </div>

          <div className="grid gap-2 sm:grid-cols-2">
            {tutor.providers.map((p) => (
              <div
                key={p.id}
                className="flex items-center justify-between rounded-lg border border-[#262631] bg-[#16161d] px-3 py-2 text-xs"
              >
                <div>
                  <div className="font-medium text-[#f4f4f6]">{p.label}</div>
                  <div className="font-mono text-[10px] text-[#6b7280]">{p.env_var}</div>
                </div>
                {p.configured ? (
                  <span className="flex items-center gap-1 text-emerald-300">
                    <CheckCircle2 className="h-3.5 w-3.5" /> Configured
                  </span>
                ) : (
                  <span className="flex items-center gap-1 text-[#6b7280]">
                    <XCircle className="h-3.5 w-3.5" /> Not set
                  </span>
                )}
              </div>
            ))}
          </div>
        </section>

        <div className="flex flex-wrap items-center justify-between gap-3">
          <button
            type="submit"
            disabled={saving}
            className="rounded-xl bg-[#facc15] px-5 py-2.5 text-sm font-semibold text-[#0b0b0e] transition hover:bg-[#eab308] disabled:opacity-60"
          >
            {saving ? "Saving..." : "Save Settings"}
          </button>

          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={handleExport}
              className="inline-flex items-center gap-1.5 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-3.5 py-2 text-xs font-medium text-[#f4f4f6] hover:border-[#facc15]/40"
            >
              <Download className="h-3.5 w-3.5" /> Export JSON
            </button>
            <input
              ref={fileRef}
              type="file"
              accept="application/json"
              onChange={handleImport}
              className="hidden"
            />
            <button
              type="button"
              onClick={() => fileRef.current?.click()}
              className="inline-flex items-center gap-1.5 rounded-xl border border-[#2e2e3b] bg-[#16161d] px-3.5 py-2 text-xs font-medium text-[#f4f4f6] hover:border-[#facc15]/40"
            >
              <Upload className="h-3.5 w-3.5" /> Import JSON
            </button>
          </div>
        </div>
      </form>
    </div>
  );
}
