from datetime import datetime
from typing import Any
from pydantic import BaseModel, Field


class TopicProgressOut(BaseModel):
    status: str
    completed_steps: list[str] = Field(default_factory=list)
    best_assessment_score: float | None = None
    independent_solves: int = 0
    hints_used: int = 0
    failed_attempts: int = 0
    time_spent_seconds: int = 0
    last_studied_at: datetime | None = None
    mastered_at: datetime | None = None


class TopicSummaryOut(BaseModel):
    id: int
    slug: str
    order_index: int
    title: str
    summary: str
    source_ref: str
    content_ready: bool
    estimated_minutes: int
    progress: TopicProgressOut


class TopicDetailOut(TopicSummaryOut):
    module_slug: str
    module_title: str
    track_slug: str
    requires_coding_evidence: bool
    content: dict[str, Any] = Field(default_factory=dict)


class TopicProgressUpdateIn(BaseModel):
    completed_step: str | None = Field(default=None, max_length=60)
    time_spent_seconds: int = Field(default=0, ge=0, le=14400)
    independent_solve_delta: int = Field(default=0, ge=0, le=10)
    hints_used_delta: int = Field(default=0, ge=0, le=20)
    failed_attempt_delta: int = Field(default=0, ge=0, le=20)
    request_mastery: bool = False


class ModuleSummaryOut(BaseModel):
    id: int
    slug: str
    order_index: int
    code: str
    title: str
    summary: str
    category: str
    level: str
    source_ref: str
    content_ready: bool
    planned_topics: list[str]
    topic_count: int
    mastered_count: int
    in_progress_count: int
    needs_revision_count: int
    progress_percent: float


class ModuleDetailOut(ModuleSummaryOut):
    track_slug: str
    topics: list[TopicSummaryOut]


class TrackOut(BaseModel):
    slug: str
    title: str
    subtitle: str
    description: str
    order_index: int
    module_count: int
    content_ready_modules: int
    topic_count: int
    mastered_count: int
    progress_percent: float


class MiniProjectOut(BaseModel):
    slug: str
    order_index: int
    title: str
    summary: str
    concepts_used: list[str]
    requirements: list[str]
    starter_code: str
    submitted_code: str = ""
    reference_solution: str = ""
    status: str
    content_ready: bool


class MiniProjectUpdateIn(BaseModel):
    submitted_code: str | None = None
    status: str | None = None


class TopicAssessIn(BaseModel):
    answers: dict[str, int] = Field(default_factory=dict)
    time_spent_seconds: int = Field(default=0, ge=0, le=14400)


class ChecklistItemOut(BaseModel):
    slug: str
    group_name: str
    order_index: int
    label: str
    linked_module_slug: str | None
    checked: bool
    verified_by_evidence: bool


class ChecklistToggleIn(BaseModel):
    checked: bool


class ProblemSummaryOut(BaseModel):
    slug: str
    title: str
    difficulty: str
    topic_tags: list[str]
    pattern_tags: list[str]
    source_type: str
    linked_module_slug: str | None
    solved: bool
    attempted: bool


class ProblemDetailOut(ProblemSummaryOut):
    description: str
    input_format: str
    output_format: str
    constraints: list[str]
    examples: list[dict[str, Any]]
    starter_code: str
    test_cases: list[dict[str, Any]]
    hints: list[str]
    time_complexity: str
    space_complexity: str
    edge_cases: list[str]
    external_links: list[dict[str, Any]]


class SubmissionCreateIn(BaseModel):
    code: str
    passed_count: int = Field(ge=0)
    total_count: int = Field(ge=0)
    failed_case_summary: str | None = None
    execution_ms: float | None = Field(default=None, ge=0)
    used_hint: bool = False
    hints_count: int = Field(default=0, ge=0)
    submitted_time_complexity: str | None = Field(default=None, max_length=60)
    submitted_space_complexity: str | None = Field(default=None, max_length=60)


class SubmissionOut(BaseModel):
    id: int
    passed_count: int
    total_count: int
    failed_case_summary: str | None
    execution_ms: float | None
    used_hint: bool
    hints_count: int
    submitted_time_complexity: str | None
    submitted_space_complexity: str | None
    is_accepted: bool
    created_at: datetime


class RevisionItemOut(BaseModel):
    id: int
    entity_type: str
    entity_id: int
    title: str
    track_slug: str
    ease_factor: float
    interval_days: int
    repetitions: int
    priority_boost: int
    due_at: datetime
    last_reviewed_at: datetime | None
    last_rating: int | None
    is_overdue: bool


class MistakeOut(BaseModel):
    id: int
    topic_id: int | None
    problem_id: int | None
    category: str
    description: str
    fix_note: str | None
    resolved: bool
    created_at: datetime


class MistakeCreateIn(BaseModel):
    category: str = Field(default="logic", min_length=1, max_length=80)
    description: str = Field(min_length=2, max_length=500)
    fix_note: str | None = Field(default=None, max_length=500)
    topic_slug: str | None = None
    problem_slug: str | None = None


class MistakeUpdateIn(BaseModel):
    resolved: bool | None = None
    fix_note: str | None = Field(default=None, max_length=500)


class ManualRevisionCreateIn(BaseModel):
    title: str = Field(min_length=2, max_length=220)
    track_slug: str = Field(default="python", pattern="^(python|dsa|career)$")
    due_in_days: int = Field(default=0, ge=0, le=365)
    priority_boost: int = Field(default=1, ge=0, le=5)


class CareerItemOut(BaseModel):
    slug: str
    item_type: str
    order_index: int
    title: str
    summary: str
    subtopics: list[str]
    status: str
    notes: str


class CareerItemUpdateIn(BaseModel):
    status: str | None = None
    notes: str | None = None


class SettingsOut(BaseModel):
    active_track: str
    daily_lesson_target: int
    daily_problem_target: int
    daily_minutes_target: int
    pyodide_timeout_ms: int
    ai_provider: str
    ai_model: str
    mentor_strictness: str
    preferred_target_company: str


class SettingsUpdateIn(BaseModel):
    active_track: str | None = Field(default=None, pattern="^(python|dsa|career)$")
    daily_lesson_target: int | None = Field(default=None, ge=1, le=20)
    daily_problem_target: int | None = Field(default=None, ge=1, le=50)
    daily_minutes_target: int | None = Field(default=None, ge=10, le=600)
    pyodide_timeout_ms: int | None = Field(default=None, ge=1000, le=30000)
    ai_provider: str | None = Field(default=None, pattern="^(gemini|openai|anthropic|ollama)$")
    ai_model: str | None = Field(default=None, min_length=1, max_length=100)
    mentor_strictness: str | None = Field(default=None, pattern="^(gentle|balanced|strict)$")
    preferred_target_company: str | None = Field(default=None, min_length=2, max_length=120)


class ImportBackupIn(BaseModel):
    version: int = 1
    settings: dict[str, Any] | None = None
    topic_progress: list[dict[str, Any]] = Field(default_factory=list)
    checklist_items: list[dict[str, Any]] = Field(default_factory=list)
    career_items: list[dict[str, Any]] = Field(default_factory=list)
    study_sessions: list[dict[str, Any]] = Field(default_factory=list)
    mistakes: list[dict[str, Any]] = Field(default_factory=list)
    revision_items: list[dict[str, Any]] = Field(default_factory=list)
    user_notes: list[dict[str, Any]] = Field(default_factory=list)


class TutorChatIn(BaseModel):
    mode: str = Field(default="explain_simpler", max_length=60)
    message: str = Field(min_length=1, max_length=4000)
    code_snippet: str | None = Field(default=None, max_length=8000)
    conversation_id: int | None = None
    context_type: str | None = Field(default=None, max_length=40)
    context_slug: str | None = Field(default=None, max_length=120)
