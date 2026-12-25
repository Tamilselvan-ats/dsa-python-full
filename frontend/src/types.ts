export type MasteryStatus =
  | "NOT_STARTED"
  | "IN_PROGRESS"
  | "PRACTICING"
  | "NEEDS_REVISION"
  | "MASTERED";

export interface TrackStats {
  slug: string;
  module_count: number;
  content_ready_modules: number;
  topic_count: number;
  mastered_count: number;
  in_progress_count: number;
  practicing_count: number;
  needs_revision_count: number;
  progress_percent: number;
}

export interface DashboardData {
  active_track: string;
  target_company: string;
  streak_days: number;
  python_progress: TrackStats;
  dsa_progress: TrackStats;
  problems: { total: number; solved: number };
  checklist: { total: number; checked: number };
  mini_projects: { total: number; mastered: number };
  career_tracks: { total: number; mastered: number };
  unresolved_mistakes: number;
  daily_target: {
    lesson_target: number;
    problem_target: number;
    minutes_target: number;
    minutes_today: number;
    actions_today: number;
    problems_solved_today: number;
  };
  recent_activity: Array<{
    id: number;
    study_date: string;
    section: string;
    summary: string;
    duration_seconds: number;
    created_at: string;
  }>;
  upcoming_revisions: Array<{
    id: number;
    entity_type: string;
    title: string;
    track_slug: string;
    due_at: string;
    priority_boost: number;
    is_overdue: boolean;
  }>;
  weakest_topics: Array<{
    topic_slug: string;
    topic_title: string;
    module_code: string;
    status: MasteryStatus;
    failed_attempts: number;
    best_assessment_score: number | null;
  }>;
  recommended_next_lesson: {
    topic_slug: string;
    topic_title: string;
    module_slug: string;
    module_code: string;
    module_title: string;
    track_slug: string;
    status: MasteryStatus;
    content_ready: boolean;
    estimated_minutes: number;
  } | null;
}

export interface ModuleSummary {
  id: number;
  slug: string;
  order_index: number;
  code: string;
  title: string;
  summary: string;
  category: string;
  level: string;
  source_ref: string;
  content_ready: boolean;
  planned_topics: string[];
  topic_count: number;
  mastered_count: number;
  in_progress_count: number;
  needs_revision_count: number;
  progress_percent: number;
}

export interface TopicProgress {
  status: MasteryStatus;
  completed_steps: string[];
  best_assessment_score: number | null;
  independent_solves: number;
  hints_used: number;
  failed_attempts: number;
  time_spent_seconds: number;
  last_studied_at: string | null;
  mastered_at: string | null;
}

export interface TopicSummary {
  id: number;
  slug: string;
  order_index: number;
  title: string;
  summary: string;
  source_ref: string;
  content_ready: boolean;
  estimated_minutes: number;
  progress: TopicProgress;
}

export interface ModuleDetail extends ModuleSummary {
  track_slug: string;
  topics: TopicSummary[];
}

export interface MiniProject {
  slug: string;
  order_index: number;
  title: string;
  summary: string;
  concepts_used: string[];
  requirements: string[];
  starter_code: string;
  submitted_code: string;
  reference_solution: string;
  status: MasteryStatus;
  content_ready: boolean;
}

export interface TopicTable {
  title: string;
  headers: string[];
  rows: string[][];
}

export interface TopicDemo {
  title: string;
  code: string;
  expected_output: string;
  line_by_line: Array<{ line: string; explanation: string }>;
  trace?: string[];
}

export interface TopicMistake {
  title: string;
  wrong: string;
  right: string;
  explanation: string;
}

export interface GuidedExercise {
  id: string;
  difficulty: string;
  prompt: string;
  starter_code: string;
  hints: string[];
  solution: string;
}

export interface IndependentExercise {
  id: string;
  difficulty: string;
  prompt: string;
  starter_code: string;
  test_hint: string;
  solution: string;
}

export interface AssessmentItem {
  id: string;
  type: string;
  prompt: string;
  options: string[];
}

export interface DryRunStep {
  step: string;
  state: string;
  note: string;
}

export interface ApproachComparison {
  brute_force: { code: string; time: string; space: string };
  optimal: { code: string; time: string; space: string };
  key_insight?: string;
}

export interface TopicContent {
  source?: string;
  learning_loop?: string[];
  why_it_exists?: string;
  concept_paragraphs?: string[];
  analogy?: string;
  syntax_variations?: Array<{ label: string; code: string }>;
  tables?: TopicTable[];
  demos?: TopicDemo[];
  common_mistakes?: TopicMistake[];
  dry_run_steps?: DryRunStep[];
  comparison?: ApproachComparison | null;
  edge_cases?: string[];
  complexity?: { time: string; space: string };
  linked_problem_slugs?: string[];
  guided_exercises?: GuidedExercise[];
  independent_exercises?: IndependentExercise[];
  assessment_items?: AssessmentItem[];
  official_links?: Array<{ label: string; url: string }>;
}

export interface ProblemDetail extends ProblemSummary {
  description: string;
  input_format: string;
  output_format: string;
  constraints: string[];
  examples: Array<{ input: string; output: string; explanation?: string }>;
  starter_code: string;
  test_cases: Array<{ input: Record<string, unknown>; expected: unknown; hidden?: boolean }>;
  hints: string[];
  time_complexity: string;
  space_complexity: string;
  edge_cases: string[];
  external_links: Array<{ label: string; url: string }>;
}

export interface ProblemSolutions {
  slug: string;
  brute_force_solution: { code?: string; time?: string; space?: string };
  optimal_solution: { code?: string; time?: string; space?: string };
  time_complexity: string;
  space_complexity: string;
}

export interface SubmissionRecord {
  id: number;
  passed_count: number;
  total_count: number;
  failed_case_summary: string | null;
  execution_ms: number | null;
  used_hint: boolean;
  hints_count: number;
  submitted_time_complexity: string | null;
  submitted_space_complexity: string | null;
  is_accepted: boolean;
  created_at: string;
}

export interface TopicDetail extends TopicSummary {
  module_slug: string;
  module_title: string;
  track_slug: string;
  requires_coding_evidence: boolean;
  content: TopicContent;
}

export interface TopicProgressResponse {
  topic_slug: string;
  progress: TopicProgress;
  mastery_granted: boolean;
  mastery_eligible: boolean;
  mastery_blockers: string[];
}

export interface TopicAssessResponse {
  topic_slug: string;
  score_percent: number;
  correct_count: number;
  total_count: number;
  passed: boolean;
  mastery_granted: boolean;
  mastery_blockers: string[];
  results: Array<{
    id: string;
    chosen: number | null;
    correct_index: number;
    is_correct: boolean;
    explanation: string;
  }>;
  progress: TopicProgress;
}

export interface PythonAppendix {
  module_index: Array<{ module: string; tools: string; reason: string }>;
  official_links: Array<{ label: string; url: string }>;
}

export interface ChecklistItem {
  slug: string;
  group_name: string;
  order_index: number;
  label: string;
  linked_module_slug: string | null;
  checked: boolean;
  verified_by_evidence: boolean;
}

export interface ProblemSummary {
  slug: string;
  title: string;
  difficulty: "easy" | "medium" | "hard";
  topic_tags: string[];
  pattern_tags: string[];
  source_type: string;
  linked_module_slug: string | null;
  solved: boolean;
  attempted: boolean;
}

export interface RevisionData {
  queue: Array<{
    id: number;
    entity_type: string;
    entity_id: number;
    title: string;
    track_slug: string;
    ease_factor: number;
    interval_days: number;
    repetitions: number;
    priority_boost: number;
    due_at: string;
    last_reviewed_at: string | null;
    last_rating: number | null;
    is_overdue: boolean;
  }>;
  overdue_count: number;
  mistakes: Array<{
    id: number;
    topic_id: number | null;
    problem_id: number | null;
    category: string;
    description: string;
    fix_note: string | null;
    resolved: boolean;
    created_at: string;
  }>;
}

export interface CareerItem {
  slug: string;
  item_type: "track" | "mock_round";
  order_index: number;
  title: string;
  summary: string;
  subtopics: string[];
  status: MasteryStatus;
  notes: string;
}

export interface AnalyticsData {
  streak_days: number;
  total_time_minutes: number;
  independent_solves: number;
  hints_used: number;
  failed_attempts: number;
  python: TrackStats;
  dsa: TrackStats;
  state_distribution: Record<MasteryStatus, number>;
  module_breakdown: Array<{
    track_slug: string;
    slug: string;
    code: string;
    title: string;
    category: string;
    total: number;
    mastered: number;
    percent: number;
    content_ready: boolean;
  }>;
  category_breakdown: Array<{
    track_slug: string;
    category: string;
    total: number;
    mastered: number;
    percent: number;
  }>;
  difficulty_stats: Array<{
    difficulty: "easy" | "medium" | "hard";
    total_problems: number;
    solved_problems: number;
    attempts: number;
    accepted: number;
    accuracy_percent: number;
  }>;
  submission_ratio: {
    independent_accepted: number;
    hinted_accepted: number;
    total_attempts: number;
  };
  weakest_topics: Array<{
    topic_slug: string;
    topic_title: string;
    module_code: string;
    track_slug: string;
    status: MasteryStatus;
    failed_attempts: number;
    best_assessment_score: number | null;
  }>;
  mistakes_by_category: Array<{ category: string; count: number }>;
  activity_14d: Array<{ date: string; minutes: number; actions: number }>;
}

export interface TutorStatus {
  available: boolean;
  selected_provider: string;
  selected_model: string;
  mentor_strictness: string;
  key_storage: string;
  core_platform_works_without_ai: boolean;
  interactive_chat_milestone: string;
  active_default_provider: string;
  providers: Array<{
    id: string;
    label: string;
    configured: boolean;
    default_model: string;
    env_var: string;
  }>;
}

export interface TutorMode {
  id: string;
  label: string;
  description: string;
}

export interface TutorMessage {
  role: "user" | "assistant";
  content: string;
  mode: string;
  source_label?: "ai_supplementary" | "offline_guidance" | "provider_error_fallback";
  used_live_ai?: boolean;
  provider?: string;
  model?: string;
  verified_curriculum_refs?: Array<{
    type: string;
    slug: string;
    title: string;
    source: string;
  }>;
  created_at: string;
}

export interface TutorConversationSummary {
  id: number;
  mode: string;
  context_type: string | null;
  context_slug: string | null;
  message_count: number;
  preview: string;
  updated_at: string;
}

export interface TutorConversationDetail {
  id: number;
  mode: string;
  context_type: string | null;
  context_slug: string | null;
  messages: TutorMessage[];
  updated_at: string;
}

export interface AppSettings {
  active_track: "python" | "dsa" | "career";
  daily_lesson_target: number;
  daily_problem_target: number;
  daily_minutes_target: number;
  pyodide_timeout_ms: number;
  ai_provider: "gemini" | "openai" | "anthropic" | "ollama";
  ai_model: string;
  mentor_strictness: "gentle" | "balanced" | "strict";
  preferred_target_company: string;
}
