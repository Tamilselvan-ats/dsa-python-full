from datetime import UTC, datetime
from sqlalchemy import (
    JSON,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


def utcnow() -> datetime:
    return datetime.now(UTC)


class MasteryStatus:
    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    PRACTICING = "PRACTICING"
    NEEDS_REVISION = "NEEDS_REVISION"
    MASTERED = "MASTERED"

    ALL = (
        NOT_STARTED,
        IN_PROGRESS,
        PRACTICING,
        NEEDS_REVISION,
        MASTERED,
    )


class Track(Base):
    __tablename__ = "tracks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(160))
    subtitle: Mapped[str] = mapped_column(String(300), default="")
    description: Mapped[str] = mapped_column(Text, default="")
    order_index: Mapped[int] = mapped_column(Integer, default=0)

    modules: Mapped[list["Module"]] = relationship(
        back_populates="track",
        cascade="all, delete-orphan",
        order_by="Module.order_index",
    )


class Module(Base):
    __tablename__ = "modules"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.id", ondelete="CASCADE"), index=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    code: Mapped[str] = mapped_column(String(24), default="")  # e.g. "Ch 01", "M 02", "C 01"
    title: Mapped[str] = mapped_column(String(200))
    summary: Mapped[str] = mapped_column(Text, default="")
    category: Mapped[str] = mapped_column(String(80), default="core")
    level: Mapped[str] = mapped_column(String(40), default="foundation")
    source_ref: Mapped[str] = mapped_column(String(40), default="academy")  # handbook | academy | career
    content_ready: Mapped[bool] = mapped_column(Boolean, default=False)
    planned_topics: Mapped[list[str]] = mapped_column(JSON, default=list)

    track: Mapped["Track"] = relationship(back_populates="modules")
    topics: Mapped[list["Topic"]] = relationship(
        back_populates="module",
        cascade="all, delete-orphan",
        order_by="Topic.order_index",
    )


class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    module_id: Mapped[int] = mapped_column(ForeignKey("modules.id", ondelete="CASCADE"), index=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    title: Mapped[str] = mapped_column(String(220))
    summary: Mapped[str] = mapped_column(Text, default="")
    source_ref: Mapped[str] = mapped_column(String(40), default="handbook")
    content_ready: Mapped[bool] = mapped_column(Boolean, default=False)
    requires_coding_evidence: Mapped[bool] = mapped_column(Boolean, default=True)
    estimated_minutes: Mapped[int] = mapped_column(Integer, default=20)
    content: Mapped[dict] = mapped_column(JSON, default=dict)
    # Structured content follows the 6-stage teaching engine:
    # explanation, analogies, syntax_variations, visual_notes, demos, common_mistakes,
    # guided_exercises, independent_exercises, assessment_items, official_links, dry_run_steps

    module: Mapped["Module"] = relationship(back_populates="topics")
    progress: Mapped["TopicProgress | None"] = relationship(
        back_populates="topic",
        cascade="all, delete-orphan",
        uselist=False,
    )


class TopicProgress(Base):
    __tablename__ = "topic_progress"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int] = mapped_column(
        ForeignKey("topics.id", ondelete="CASCADE"), unique=True, index=True
    )
    status: Mapped[str] = mapped_column(String(24), default=MasteryStatus.NOT_STARTED, index=True)
    completed_steps: Mapped[list[str]] = mapped_column(JSON, default=list)
    best_assessment_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    independent_solves: Mapped[int] = mapped_column(Integer, default=0)
    hints_used: Mapped[int] = mapped_column(Integer, default=0)
    failed_attempts: Mapped[int] = mapped_column(Integer, default=0)
    time_spent_seconds: Mapped[int] = mapped_column(Integer, default=0)
    last_studied_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    mastered_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )

    topic: Mapped["Topic"] = relationship(back_populates="progress")


class MiniProject(Base):
    __tablename__ = "mini_projects"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    title: Mapped[str] = mapped_column(String(200))
    summary: Mapped[str] = mapped_column(Text, default="")
    concepts_used: Mapped[list[str]] = mapped_column(JSON, default=list)
    requirements: Mapped[list[str]] = mapped_column(JSON, default=list)
    starter_code: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(24), default=MasteryStatus.NOT_STARTED)
    submitted_code: Mapped[str] = mapped_column(Text, default="")
    content_ready: Mapped[bool] = mapped_column(Boolean, default=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )


class ChecklistItem(Base):
    __tablename__ = "checklist_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    group_name: Mapped[str] = mapped_column(String(100), index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    label: Mapped[str] = mapped_column(String(320))
    linked_module_slug: Mapped[str | None] = mapped_column(String(100), nullable=True)
    checked: Mapped[bool] = mapped_column(Boolean, default=False)
    verified_by_evidence: Mapped[bool] = mapped_column(Boolean, default=False)


class Problem(Base):
    __tablename__ = "problems"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(220))
    difficulty: Mapped[str] = mapped_column(String(20), index=True)  # easy | medium | hard
    description: Mapped[str] = mapped_column(Text, default="")
    input_format: Mapped[str] = mapped_column(Text, default="")
    output_format: Mapped[str] = mapped_column(Text, default="")
    constraints: Mapped[list[str]] = mapped_column(JSON, default=list)
    examples: Mapped[list[dict]] = mapped_column(JSON, default=list)
    topic_tags: Mapped[list[str]] = mapped_column(JSON, default=list)
    pattern_tags: Mapped[list[str]] = mapped_column(JSON, default=list)
    starter_code: Mapped[str] = mapped_column(Text, default="")
    test_cases: Mapped[list[dict]] = mapped_column(JSON, default=list)
    hints: Mapped[list[str]] = mapped_column(JSON, default=list)
    brute_force_solution: Mapped[dict] = mapped_column(JSON, default=dict)
    optimal_solution: Mapped[dict] = mapped_column(JSON, default=dict)
    time_complexity: Mapped[str] = mapped_column(String(60), default="")
    space_complexity: Mapped[str] = mapped_column(String(60), default="")
    edge_cases: Mapped[list[str]] = mapped_column(JSON, default=list)
    external_links: Mapped[list[dict]] = mapped_column(JSON, default=list)
    source_type: Mapped[str] = mapped_column(String(30), default="original")
    linked_module_slug: Mapped[str | None] = mapped_column(String(100), nullable=True)

    submissions: Mapped[list["Submission"]] = relationship(
        back_populates="problem", cascade="all, delete-orphan"
    )


class Submission(Base):
    __tablename__ = "submissions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    problem_id: Mapped[int | None] = mapped_column(
        ForeignKey("problems.id", ondelete="CASCADE"), nullable=True, index=True
    )
    topic_id: Mapped[int | None] = mapped_column(
        ForeignKey("topics.id", ondelete="SET NULL"), nullable=True, index=True
    )
    exercise_key: Mapped[str | None] = mapped_column(String(120), nullable=True)
    code: Mapped[str] = mapped_column(Text, default="")
    passed_count: Mapped[int] = mapped_column(Integer, default=0)
    total_count: Mapped[int] = mapped_column(Integer, default=0)
    failed_case_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    execution_ms: Mapped[float | None] = mapped_column(Float, nullable=True)
    used_hint: Mapped[bool] = mapped_column(Boolean, default=False)
    hints_count: Mapped[int] = mapped_column(Integer, default=0)
    submitted_time_complexity: Mapped[str | None] = mapped_column(String(60), nullable=True)
    submitted_space_complexity: Mapped[str | None] = mapped_column(String(60), nullable=True)
    is_accepted: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, index=True)

    problem: Mapped["Problem | None"] = relationship(back_populates="submissions")


class AssessmentAttempt(Base):
    __tablename__ = "assessment_attempts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"), index=True)
    score_percent: Mapped[float] = mapped_column(Float)
    correct_count: Mapped[int] = mapped_column(Integer, default=0)
    total_count: Mapped[int] = mapped_column(Integer, default=0)
    answers: Mapped[list[dict]] = mapped_column(JSON, default=list)
    passed: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class Mistake(Base):
    __tablename__ = "mistakes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[int | None] = mapped_column(
        ForeignKey("topics.id", ondelete="SET NULL"), nullable=True, index=True
    )
    problem_id: Mapped[int | None] = mapped_column(
        ForeignKey("problems.id", ondelete="SET NULL"), nullable=True, index=True
    )
    category: Mapped[str] = mapped_column(String(80), default="logic")
    description: Mapped[str] = mapped_column(Text)
    user_code_excerpt: Mapped[str | None] = mapped_column(Text, nullable=True)
    fix_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    resolved: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class RevisionItem(Base):
    __tablename__ = "revision_items"
    __table_args__ = (UniqueConstraint("entity_type", "entity_id", name="uq_revision_entity"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    entity_type: Mapped[str] = mapped_column(String(30), index=True)  # topic | problem
    entity_id: Mapped[int] = mapped_column(Integer, index=True)
    title: Mapped[str] = mapped_column(String(220), default="")
    track_slug: Mapped[str] = mapped_column(String(40), default="python")
    ease_factor: Mapped[float] = mapped_column(Float, default=2.5)
    interval_days: Mapped[int] = mapped_column(Integer, default=1)
    repetitions: Mapped[int] = mapped_column(Integer, default=0)
    priority_boost: Mapped[int] = mapped_column(Integer, default=0)
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, index=True)
    last_reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_rating: Mapped[int | None] = mapped_column(Integer, nullable=True)


class UserNote(Base):
    __tablename__ = "user_notes"
    __table_args__ = (UniqueConstraint("entity_type", "entity_id", name="uq_note_entity"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    entity_type: Mapped[str] = mapped_column(String(30), index=True)  # topic | problem | career
    entity_id: Mapped[int] = mapped_column(Integer, index=True)
    body: Mapped[str] = mapped_column(Text, default="")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )


class StudySession(Base):
    __tablename__ = "study_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    study_date: Mapped[str] = mapped_column(String(10), index=True)  # YYYY-MM-DD
    section: Mapped[str] = mapped_column(String(60), default="dashboard")
    duration_seconds: Mapped[int] = mapped_column(Integer, default=0)
    actions_count: Mapped[int] = mapped_column(Integer, default=1)
    summary: Mapped[str] = mapped_column(String(240), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class CareerItem(Base):
    __tablename__ = "career_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    item_type: Mapped[str] = mapped_column(String(30), default="track")  # track | mock_round
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    title: Mapped[str] = mapped_column(String(200))
    summary: Mapped[str] = mapped_column(Text, default="")
    subtopics: Mapped[list[str]] = mapped_column(JSON, default=list)
    status: Mapped[str] = mapped_column(String(24), default=MasteryStatus.NOT_STARTED)
    notes: Mapped[str] = mapped_column(Text, default="")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )


class AIConversation(Base):
    __tablename__ = "ai_conversations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    mode: Mapped[str] = mapped_column(String(60), default="explain")
    context_type: Mapped[str | None] = mapped_column(String(40), nullable=True)
    context_slug: Mapped[str | None] = mapped_column(String(120), nullable=True)
    messages: Mapped[list[dict]] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )


class AppSetting(Base):
    __tablename__ = "app_settings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    active_track: Mapped[str] = mapped_column(String(40), default="python")
    daily_lesson_target: Mapped[int] = mapped_column(Integer, default=1)
    daily_problem_target: Mapped[int] = mapped_column(Integer, default=2)
    daily_minutes_target: Mapped[int] = mapped_column(Integer, default=60)
    pyodide_timeout_ms: Mapped[int] = mapped_column(Integer, default=5000)
    ai_provider: Mapped[str] = mapped_column(String(40), default="gemini")
    ai_model: Mapped[str] = mapped_column(String(100), default="gemini-2.5-flash")
    mentor_strictness: Mapped[str] = mapped_column(String(30), default="balanced")
    preferred_target_company: Mapped[str] = mapped_column(
        String(120), default="Google Software Engineer (SWE)"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )
