import { useEffect, useRef, useState } from "react";
import {
  Bot,
  CheckCircle2,
  Code2,
  Lock,
  MessageSquarePlus,
  Send,
  Trash2,
  XCircle,
} from "lucide-react";
import { api } from "../api/client";
import type {
  TutorConversationSummary,
  TutorMessage,
  TutorMode,
  TutorStatus,
} from "../types";
import { ErrorBanner, LoadingState } from "../components/UI";

export function AITutorPage() {
  const [status, setStatus] = useState<TutorStatus | null>(null);
  const [modes, setModes] = useState<TutorMode[]>([]);
  const [conversations, setConversations] = useState<TutorConversationSummary[]>([]);
  const [activeConvId, setActiveConvId] = useState<number | null>(null);
  const [messages, setMessages] = useState<TutorMessage[]>([]);

  const [mode, setMode] = useState("explain_simpler");
  const [contextType, setContextType] = useState<string>("");
  const [contextSlug, setContextSlug] = useState("");
  const [showCodeBox, setShowCodeBox] = useState(false);
  const [codeSnippet, setCodeSnippet] = useState("");
  const [draft, setDraft] = useState("");
  const [sending, setSending] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const bottomRef = useRef<HTMLDivElement>(null);

  const loadMeta = () => {
    setError(null);
    Promise.all([api.tutorStatus(), api.tutorModes(), api.tutorConversations()])
      .then(([st, ms, convs]) => {
        setStatus(st);
        setModes(ms);
        setConversations(convs);
      })
      .catch((err: Error) => setError(err.message));
  };

  useEffect(loadMeta, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages.length, sending]);

  const startNewChat = () => {
    setActiveConvId(null);
    setMessages([]);
    setDraft("");
    setCodeSnippet("");
    setError(null);
  };

  const openConversation = async (id: number) => {
    try {
      const detail = await api.tutorConversation(id);
      setActiveConvId(detail.id);
      setMode(detail.mode);
      setMessages(detail.messages);
      setContextType(detail.context_type ?? "");
      setContextSlug(detail.context_slug ?? "");
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const removeConversation = async (id: number) => {
    try {
      await api.deleteTutorConversation(id);
      setConversations((prev) => prev.filter((c) => c.id !== id));
      if (activeConvId === id) startNewChat();
    } catch (err) {
      setError((err as Error).message);
    }
  };

  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!draft.trim() || sending) return;
    setSending(true);
    setError(null);
    try {
      const res = await api.tutorChat({
        mode,
        message: draft.trim(),
        code_snippet: showCodeBox && codeSnippet.trim() ? codeSnippet.trim() : undefined,
        conversation_id: activeConvId,
        context_type: contextType || null,
        context_slug: contextType && contextType !== "weak_topics" ? contextSlug.trim() || null : null,
      });
      setActiveConvId(res.conversation_id);
      setMessages(res.messages);
      setDraft("");
      setCodeSnippet("");
      const updatedList = await api.tutorConversations();
      setConversations(updatedList);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setSending(false);
    }
  };

  if (error && !status) return <ErrorBanner message={error} onRetry={loadMeta} />;
  if (!status) return <LoadingState label="Initializing AI Personal Tutor..." />;

  const activeModeObj = modes.find((m) => m.id === mode);

  return (
    <div className="space-y-5">
      {/* Header */}
      <div className="flex flex-col justify-between gap-3 sm:flex-row sm:items-end">
        <div>
          <div className="text-xs font-medium uppercase tracking-wider text-[#facc15]">
            Optional Socratic Mentor
          </div>
          <h1 className="mt-1 text-2xl font-bold tracking-tight">AI Personal Tutor</h1>
          <p className="mt-1 max-w-2xl text-sm text-[#9ca3af]">
            12 mentor modes, strict step-by-step coaching, source-labeled answers, and zero browser
            API keys. Works gracefully with or without a live LLM key.
          </p>
        </div>

        <span
          className={`inline-flex items-center gap-1.5 self-start rounded-full border px-3 py-1 text-xs font-medium ${
            status.available
              ? "border-emerald-500/30 bg-emerald-500/10 text-emerald-300"
              : "border-[#2e2e3b] bg-[#1a1a22] text-[#9ca3af]"
          }`}
        >
          {status.available ? (
            <>
              <CheckCircle2 className="h-3.5 w-3.5" /> {status.selected_provider} (
              {status.selected_model})
            </>
          ) : (
            <>
              <XCircle className="h-3.5 w-3.5" /> Offline Mode (Optional Key Not Set)
            </>
          )}
        </span>
      </div>

      {/* Security note */}
      <div className="flex items-center gap-2 rounded-xl border border-[#262631] bg-[#121217] px-3.5 py-2 text-[11px] text-[#9ca3af]">
        <Lock className="h-3.5 w-3.5 shrink-0 text-[#facc15]" />
        <span>
          Keys live exclusively in server <code>.env</code>. AI replies are tagged{" "}
          <strong>AI Supplementary</strong> and never auto-mark any topic as{" "}
          <strong>MASTERED</strong>.
        </span>
      </div>

      {error ? <ErrorBanner message={error} /> : null}

      <div className="grid gap-4 lg:grid-cols-4">
        {/* Left: History Sidebar */}
        <aside className="card-surface flex flex-col gap-3 p-4 lg:h-[620px]">
          <button
            onClick={startNewChat}
            className="inline-flex items-center justify-center gap-2 rounded-xl bg-[#facc15] px-3 py-2 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308]"
          >
            <MessageSquarePlus className="h-4 w-4" /> New Mentor Thread
          </button>

          <div className="text-[11px] font-semibold uppercase tracking-wider text-[#6b7280]">
            Saved Threads ({conversations.length})
          </div>

          <div className="flex-1 space-y-1.5 overflow-y-auto pr-1">
            {conversations.length === 0 ? (
              <p className="text-xs text-[#6b7280]">
                No conversations yet. Pick a mentor mode and ask a question.
              </p>
            ) : (
              conversations.map((c) => (
                <div
                  key={c.id}
                  className={`group flex items-start justify-between gap-2 rounded-lg border px-2.5 py-2 text-xs transition ${
                    activeConvId === c.id
                      ? "border-[#facc15]/40 bg-[#facc15]/10 text-[#facc15]"
                      : "border-[#262631] bg-[#16161d] text-[#d1d5db] hover:border-[#363646]"
                  }`}
                >
                  <button
                    onClick={() => openConversation(c.id)}
                    className="min-w-0 flex-1 text-left"
                  >
                    <div className="truncate font-medium">{c.preview}</div>
                    <div className="mt-0.5 text-[10px] text-[#6b7280]">
                      {c.mode.replace("_", " ")} • {c.message_count} msgs
                    </div>
                  </button>
                  <button
                    aria-label="Delete conversation"
                    onClick={() => removeConversation(c.id)}
                    className="text-[#6b7280] opacity-60 hover:text-rose-300 hover:opacity-100"
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              ))
            )}
          </div>
        </aside>

        {/* Right: Chat Panel */}
        <section className="card-surface flex flex-col lg:col-span-3 lg:h-[620px]">
          {/* Mode + Context Controls */}
          <div className="space-y-2 border-b border-[#22222c] p-4">
            <div className="flex flex-wrap items-center gap-2">
              <select
                aria-label="Mentor mode"
                value={mode}
                onChange={(e) => setMode(e.target.value)}
                className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs font-medium text-[#f4f4f6] outline-none focus:border-[#facc15]"
              >
                {modes.map((m) => (
                  <option key={m.id} value={m.id}>
                    {m.label}
                  </option>
                ))}
              </select>

              <select
                aria-label="Ground context"
                value={contextType}
                onChange={(e) => setContextType(e.target.value)}
                className="rounded-lg border border-[#2e2e3b] bg-[#16161d] px-3 py-1.5 text-xs text-[#d1d5db] outline-none focus:border-[#facc15]"
              >
                <option value="">No DB context</option>
                <option value="weak_topics">Ground in Weakest Topics</option>
                <option value="problem">Ground in Problem slug</option>
                <option value="topic">Ground in Topic slug</option>
              </select>

              {contextType === "problem" || contextType === "topic" ? (
                <input
                  type="text"
                  value={contextSlug}
                  onChange={(e) => setContextSlug(e.target.value)}
                  placeholder={
                    contextType === "problem"
                      ? "e.g. two-sum-hashmap"
                      : "e.g. py-ch16-mutability-hashing-t03"
                  }
                  className="flex-1 rounded-lg border border-[#2e2e3b] bg-[#0d0d12] px-3 py-1.5 font-mono text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
                />
              ) : null}

              <button
                type="button"
                onClick={() => setShowCodeBox((v) => !v)}
                className={`ml-auto inline-flex items-center gap-1 rounded-lg border px-2.5 py-1.5 text-xs ${
                  showCodeBox
                    ? "border-[#facc15]/40 bg-[#facc15]/10 text-[#facc15]"
                    : "border-[#2e2e3b] bg-[#16161d] text-[#9ca3af]"
                }`}
              >
                <Code2 className="h-3.5 w-3.5" /> Code
              </button>
            </div>
            {activeModeObj ? (
              <div className="text-[11px] text-[#9ca3af]">{activeModeObj.description}</div>
            ) : null}
          </div>

          {/* Messages */}
          <div className="flex-1 space-y-4 overflow-y-auto p-4">
            {messages.length === 0 ? (
              <div className="flex h-full flex-col items-center justify-center text-center">
                <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-[#facc15]/12 text-[#facc15]">
                  <Bot className="h-6 w-6" />
                </div>
                <h2 className="mt-3 text-sm font-semibold text-[#f4f4f6]">
                  Ask your strict Python &amp; DSA mentor
                </h2>
                <p className="mt-1 max-w-md text-xs leading-relaxed text-[#9ca3af]">
                  Try asking for a progressive hint, pasting a buggy snippet, requesting a
                  line-by-line trace, or generating a personalized revision plan from your weakest
                  topics.
                </p>
              </div>
            ) : (
              messages.map((m, idx) => (
                <div
                  key={idx}
                  className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}
                >
                  <div
                    className={`max-w-[88%] space-y-2 rounded-2xl px-4 py-3 text-xs leading-relaxed ${
                      m.role === "user"
                        ? "bg-[#facc15] text-[#0b0b0e] font-medium"
                        : "border border-[#262631] bg-[#16161d] text-[#e5e7eb]"
                    }`}
                  >
                    {m.role === "assistant" ? (
                      <div className="flex flex-wrap items-center gap-1.5 text-[10px]">
                        <span
                          className={`rounded-full border px-2 py-0.5 font-semibold ${
                            m.used_live_ai
                              ? "border-sky-500/30 bg-sky-500/10 text-sky-300"
                              : "border-amber-500/30 bg-amber-500/10 text-amber-300"
                          }`}
                        >
                          {m.source_label === "ai_supplementary"
                            ? "AI Supplementary"
                            : m.source_label === "offline_guidance"
                            ? "Offline Guidance"
                            : "Provider Fallback"}
                        </span>
                        {m.verified_curriculum_refs && m.verified_curriculum_refs.length > 0 ? (
                          <span className="rounded-full border border-emerald-500/30 bg-emerald-500/10 px-2 py-0.5 text-emerald-300">
                            Verified Context:{" "}
                            {m.verified_curriculum_refs.map((r) => r.title).join(", ")}
                          </span>
                        ) : null}
                      </div>
                    ) : null}
                    <pre className="whitespace-pre-wrap font-sans">{m.content}</pre>
                  </div>
                </div>
              ))
            )}
            {sending ? (
              <div className="text-xs text-[#9ca3af]">Mentor is thinking step by step...</div>
            ) : null}
            <div ref={bottomRef} />
          </div>

          {/* Composer */}
          <form onSubmit={handleSend} className="space-y-2 border-t border-[#22222c] p-4">
            {showCodeBox ? (
              <textarea
                rows={4}
                value={codeSnippet}
                onChange={(e) => setCodeSnippet(e.target.value)}
                placeholder="Paste Python code snippet for debugging, walkthrough, or complexity coaching..."
                className="w-full rounded-xl border border-[#262631] bg-[#0d0d12] p-2.5 font-mono text-xs text-[#f4f4f6] outline-none focus:border-[#facc15]"
              />
            ) : null}
            <div className="flex gap-2">
              <input
                type="text"
                value={draft}
                onChange={(e) => setDraft(e.target.value)}
                placeholder="Ask a concept question, request a hint, or explain your approach..."
                className="flex-1 rounded-xl border border-[#2e2e3b] bg-[#0d0d12] px-3.5 py-2.5 text-xs text-[#f4f4f6] placeholder:text-[#6b7280] outline-none focus:border-[#facc15]"
              />
              <button
                type="submit"
                disabled={sending || !draft.trim()}
                className="inline-flex items-center gap-1.5 rounded-xl bg-[#facc15] px-4 py-2.5 text-xs font-semibold text-[#0b0b0e] hover:bg-[#eab308] disabled:opacity-50"
              >
                <Send className="h-3.5 w-3.5" /> Send
              </button>
            </div>
          </form>
        </section>
      </div>
    </div>
  );
}
