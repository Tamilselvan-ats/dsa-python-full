import type {
  AnalyticsData,
  AppSettings,
  CareerItem,
  ChecklistItem,
  DashboardData,
  MiniProject,
  ModuleDetail,
  ModuleSummary,
  ProblemDetail,
  ProblemSolutions,
  ProblemSummary,
  PythonAppendix,
  RevisionData,
  SubmissionRecord,
  TopicAssessResponse,
  TopicDetail,
  TopicProgressResponse,
  TutorConversationDetail,
  TutorConversationSummary,
  TutorMessage,
  TutorMode,
  TutorStatus,
} from "../types";

function resolveApiBase(): string {
  const configured = (import.meta.env.VITE_API_BASE_URL ?? "").trim().replace(/\/+$/, "");
  if (!configured) return "/api/v1";
  return configured.endsWith("/api/v1") ? configured : `${configured}/api/v1`;
}

const BASE = resolveApiBase();

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...(init?.headers ?? {}) },
    ...init,
  });
  if (!res.ok) {
    const text = await res.text();
    let detail = text;
    try {
      const parsed = JSON.parse(text);
      if (parsed.detail) detail = String(parsed.detail);
    } catch {
      // keep raw text
    }
    throw new Error(`API ${res.status}: ${detail}`);
  }
  return (await res.json()) as T;
}

export const api = {
  dashboard: () => request<DashboardData>("/dashboard"),
  trackModules: (slug: string) => request<ModuleSummary[]>(`/tracks/${slug}/modules`),
  moduleDetail: (slug: string) => request<ModuleDetail>(`/modules/${slug}`),
  topicDetail: (slug: string) => request<TopicDetail>(`/topics/${slug}`),
  updateTopicProgress: (
    slug: string,
    payload: {
      completed_step?: string;
      time_spent_seconds?: number;
      independent_solve_delta?: number;
      hints_used_delta?: number;
      failed_attempt_delta?: number;
      request_mastery?: boolean;
    }
  ) =>
    request<TopicProgressResponse>(`/topics/${slug}/progress`, {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  assessTopic: (
    slug: string,
    payload: { answers: Record<string, number>; time_spent_seconds?: number }
  ) =>
    request<TopicAssessResponse>(`/topics/${slug}/assess`, {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  miniProjects: () => request<MiniProject[]>("/python/mini-projects"),
  updateMiniProject: (
    slug: string,
    payload: { submitted_code?: string; status?: string }
  ) =>
    request<MiniProject>(`/python/mini-projects/${slug}`, {
      method: "PUT",
      body: JSON.stringify(payload),
    }),
  pythonAppendix: () => request<PythonAppendix>("/python/appendix"),
  checklist: () => request<ChecklistItem[]>("/python/checklist"),
  toggleChecklist: (slug: string, checked: boolean) =>
    request<ChecklistItem>(`/python/checklist/${slug}`, {
      method: "PATCH",
      body: JSON.stringify({ checked }),
    }),
  problems: (difficulty?: string) =>
    request<ProblemSummary[]>(
      difficulty && difficulty !== "all" ? `/problems?difficulty=${difficulty}` : "/problems"
    ),
  problemDetail: (slug: string) => request<ProblemDetail>(`/problems/${slug}`),
  problemSolutions: (slug: string) => request<ProblemSolutions>(`/problems/${slug}/solutions`),
  problemNote: (slug: string) => request<{ slug: string; body: string }>(`/problems/${slug}/note`),
  saveProblemNote: (slug: string, body: string) =>
    request<{ slug: string; body: string }>(`/problems/${slug}/note`, {
      method: "PUT",
      body: JSON.stringify({ body }),
    }),
  problemTestBundle: (slug: string) =>
    request<{
      slug: string;
      test_cases: Array<{ input: Record<string, unknown>; expected: unknown; hidden?: boolean }>;
    }>(`/problems/${slug}/test-bundle`),
  problemSubmissions: (slug: string) =>
    request<SubmissionRecord[]>(`/problems/${slug}/submissions`),
  submitProblem: (
    slug: string,
    payload: {
      code: string;
      passed_count: number;
      total_count: number;
      failed_case_summary?: string | null;
      execution_ms?: number | null;
      used_hint?: boolean;
      hints_count?: number;
      submitted_time_complexity?: string | null;
      submitted_space_complexity?: string | null;
    }
  ) =>
    request<SubmissionRecord>(`/problems/${slug}/submissions`, {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  revision: () => request<RevisionData>("/revision"),
  reviewRevisionItem: (id: number, rating: number) =>
    request(`/revision/${id}/review?rating=${rating}`, { method: "POST" }),
  createManualRevision: (payload: {
    title: string;
    track_slug: "python" | "dsa" | "career";
    due_in_days?: number;
    priority_boost?: number;
  }) =>
    request("/revision/manual", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  deleteRevisionItem: (id: number) =>
    request(`/revision/${id}`, { method: "DELETE" }),
  createMistake: (payload: {
    category: string;
    description: string;
    fix_note?: string;
  }) =>
    request("/revision/mistakes", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  updateMistake: (id: number, payload: { resolved?: boolean; fix_note?: string }) =>
    request(`/revision/mistakes/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    }),
  career: () => request<CareerItem[]>("/career"),
  updateCareer: (slug: string, payload: { status?: string; notes?: string }) =>
    request<CareerItem>(`/career/${slug}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    }),
  analytics: () => request<AnalyticsData>("/analytics"),
  tutorStatus: () => request<TutorStatus>("/tutor/status"),
  tutorModes: () => request<TutorMode[]>("/tutor/modes"),
  tutorConversations: () => request<TutorConversationSummary[]>("/tutor/conversations"),
  tutorConversation: (id: number) =>
    request<TutorConversationDetail>(`/tutor/conversations/${id}`),
  deleteTutorConversation: (id: number) =>
    request(`/tutor/conversations/${id}`, { method: "DELETE" }),
  tutorChat: (payload: {
    mode: string;
    message: string;
    code_snippet?: string;
    conversation_id?: number | null;
    context_type?: string | null;
    context_slug?: string | null;
  }) =>
    request<{
      conversation_id: number;
      mode: string;
      messages: TutorMessage[];
      latest: TutorMessage;
    }>("/tutor/chat", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  settings: () => request<AppSettings>("/settings"),
  updateSettings: (payload: Partial<AppSettings>) =>
    request<AppSettings>("/settings", {
      method: "PUT",
      body: JSON.stringify(payload),
    }),
  exportBackup: () => request<Record<string, unknown>>("/export"),
  importBackup: (payload: Record<string, unknown>) =>
    request<{ status: string; restored: Record<string, unknown> }>("/import", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
};
