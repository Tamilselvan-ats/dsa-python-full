from datetime import UTC, datetime, timedelta
from sqlalchemy.orm import Session

from app.models import (
    MasteryStatus,
    RevisionItem,
    StudySession,
    Topic,
    TopicProgress,
)

VALID_STEPS = {
    "concept",
    "demos",
    "guided",
    "independent",
    "assessment",
    "completion",
}


def utcnow() -> datetime:
    return datetime.now(UTC)


def get_or_create_progress(db: Session, topic: Topic) -> TopicProgress:
    if topic.progress is not None:
        return topic.progress
    progress = TopicProgress(topic_id=topic.id, status=MasteryStatus.NOT_STARTED, completed_steps=[])
    db.add(progress)
    db.flush()
    return progress


def evaluate_mastery_eligibility(topic: Topic, progress: TopicProgress) -> tuple[bool, list[str]]:
    """Return whether a topic has sufficient evidence to be marked MASTERED."""
    reasons: list[str] = []
    if not topic.content_ready:
        reasons.append("Full lesson content and assessment are not yet populated.")
    if progress.best_assessment_score is None or progress.best_assessment_score < 80.0:
        reasons.append("Requires an assessment score of at least 80%.")
    if topic.requires_coding_evidence and progress.independent_solves < 1:
        reasons.append("Requires at least one independently solved practice exercise.")
    return (len(reasons) == 0, reasons)


def schedule_initial_revision(db: Session, topic: Topic, interval_days: int = 1, priority_boost: int = 0) -> RevisionItem:
    existing = (
        db.query(RevisionItem)
        .filter(RevisionItem.entity_type == "topic", RevisionItem.entity_id == topic.id)
        .first()
    )
    due_at = utcnow() + timedelta(days=interval_days)
    if existing:
        existing.due_at = min(existing.due_at, due_at) if priority_boost > 0 else due_at
        existing.priority_boost = max(existing.priority_boost, priority_boost)
        return existing

    item = RevisionItem(
        entity_type="topic",
        entity_id=topic.id,
        title=topic.title,
        track_slug=topic.module.track.slug if topic.module and topic.module.track else "python",
        interval_days=interval_days,
        repetitions=0,
        ease_factor=2.5,
        priority_boost=priority_boost,
        due_at=due_at,
    )
    db.add(item)
    return item


def apply_progress_update(
    db: Session,
    topic: Topic,
    *,
    completed_step: str | None = None,
    time_spent_seconds: int = 0,
    independent_solve_delta: int = 0,
    hints_used_delta: int = 0,
    failed_attempt_delta: int = 0,
    request_mastery: bool = False,
) -> tuple[TopicProgress, bool, list[str]]:
    """Update topic progress while enforcing strict evidence-based mastery gating."""
    progress = get_or_create_progress(db, topic)
    now = utcnow()

    steps = list(progress.completed_steps or [])
    if completed_step and completed_step in VALID_STEPS and completed_step not in steps:
        steps.append(completed_step)
        progress.completed_steps = steps

    progress.time_spent_seconds += max(0, time_spent_seconds)
    progress.independent_solves += max(0, independent_solve_delta)
    progress.hints_used += max(0, hints_used_delta)
    progress.failed_attempts += max(0, failed_attempt_delta)
    progress.last_studied_at = now

    mastery_granted = False
    reasons: list[str] = []

    if request_mastery:
        eligible, reasons = evaluate_mastery_eligibility(topic, progress)
        if eligible:
            progress.status = MasteryStatus.MASTERED
            progress.mastered_at = progress.mastered_at or now
            if "completion" not in steps:
                steps.append("completion")
                progress.completed_steps = steps
            schedule_initial_revision(db, topic, interval_days=3, priority_boost=0)
            mastery_granted = True
        else:
            if progress.status == MasteryStatus.NOT_STARTED:
                progress.status = MasteryStatus.IN_PROGRESS
    elif progress.status != MasteryStatus.MASTERED:
        if failed_attempt_delta >= 2:
            progress.status = MasteryStatus.NEEDS_REVISION
            schedule_initial_revision(db, topic, interval_days=1, priority_boost=2)
        elif independent_solve_delta > 0 or any(s in steps for s in ("guided", "independent")):
            progress.status = MasteryStatus.PRACTICING
        elif steps or time_spent_seconds > 0:
            progress.status = MasteryStatus.IN_PROGRESS

    if time_spent_seconds > 0 or completed_step or independent_solve_delta > 0:
        today = now.strftime("%Y-%m-%d")
        session_entry = StudySession(
            study_date=today,
            section=topic.module.track.slug if topic.module and topic.module.track else "academy",
            duration_seconds=max(0, time_spent_seconds),
            actions_count=1,
            summary=f"Studied: {topic.title}",
        )
        db.add(session_entry)

    db.commit()
    db.refresh(progress)
    return progress, mastery_granted, reasons


def apply_revision_rating(db: Session, item: RevisionItem, rating: int) -> RevisionItem:
    """SM-2 inspired spaced repetition scheduler (rating 1=Again, 2=Hard, 3=Good, 4=Easy)."""
    now = utcnow()
    item.last_reviewed_at = now
    item.last_rating = rating

    if rating <= 1:
        item.repetitions = 0
        item.interval_days = 1
        item.ease_factor = max(1.3, round(item.ease_factor - 0.2, 2))
        item.priority_boost = min(5, item.priority_boost + 1)
    elif rating == 2:
        item.repetitions = max(1, item.repetitions)
        item.interval_days = max(1, round(item.interval_days * 1.2))
        item.ease_factor = max(1.3, round(item.ease_factor - 0.14, 2))
    elif rating == 3:
        item.repetitions += 1
        if item.repetitions == 1:
            item.interval_days = 1
        elif item.repetitions == 2:
            item.interval_days = 4
        else:
            item.interval_days = max(2, round(item.interval_days * item.ease_factor))
        item.priority_boost = max(0, item.priority_boost - 1)
    else:  # rating >= 4
        item.repetitions += 1
        if item.repetitions == 1:
            item.interval_days = 4
        elif item.repetitions == 2:
            item.interval_days = 8
        else:
            item.interval_days = max(4, round(item.interval_days * item.ease_factor * 1.3))
        item.ease_factor = round(min(3.2, item.ease_factor + 0.15), 2)
        item.priority_boost = 0

    item.due_at = now + timedelta(days=item.interval_days)
    db.commit()
    db.refresh(item)
    return item
