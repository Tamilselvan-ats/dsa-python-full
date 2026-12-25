from datetime import UTC, datetime, timedelta
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from app.models import (
    AppSetting,
    CareerItem,
    ChecklistItem,
    MasteryStatus,
    MiniProject,
    Mistake,
    Module,
    Problem,
    RevisionItem,
    StudySession,
    Submission,
    Topic,
    TopicProgress,
    Track,
)


def utcnow() -> datetime:
    return datetime.now(UTC)


def compute_streak_days(db: Session) -> int:
    rows = db.query(StudySession.study_date).distinct().order_by(StudySession.study_date.desc()).all()
    dates = {r[0] for r in rows}
    if not dates:
        return 0
    today = utcnow().date()
    cursor = today if today.isoformat() in dates else today - timedelta(days=1)
    if cursor.isoformat() not in dates:
        return 0
    streak = 0
    while cursor.isoformat() in dates:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def compute_track_stats(db: Session, track_slug: str) -> dict:
    track = db.query(Track).filter(Track.slug == track_slug).first()
    if not track:
        return {
            "slug": track_slug,
            "module_count": 0,
            "content_ready_modules": 0,
            "topic_count": 0,
            "mastered_count": 0,
            "in_progress_count": 0,
            "practicing_count": 0,
            "needs_revision_count": 0,
            "progress_percent": 0.0,
        }
    modules = db.query(Module).filter(Module.track_id == track.id).all()
    module_ids = [m.id for m in modules]
    topics = (
        db.query(Topic)
        .options(joinedload(Topic.progress))
        .filter(Topic.module_id.in_(module_ids))
        .all()
        if module_ids
        else []
    )
    counts = {s: 0 for s in MasteryStatus.ALL}
    for t in topics:
        status = t.progress.status if t.progress else MasteryStatus.NOT_STARTED
        counts[status] = counts.get(status, 0) + 1

    total = len(topics)
    mastered = counts[MasteryStatus.MASTERED]
    pct = round((mastered / total) * 100, 1) if total > 0 else 0.0
    return {
        "slug": track_slug,
        "module_count": len(modules),
        "content_ready_modules": sum(1 for m in modules if m.content_ready),
        "topic_count": total,
        "mastered_count": mastered,
        "in_progress_count": counts[MasteryStatus.IN_PROGRESS],
        "practicing_count": counts[MasteryStatus.PRACTICING],
        "needs_revision_count": counts[MasteryStatus.NEEDS_REVISION],
        "progress_percent": pct,
    }


def get_recommended_next_topic(db: Session, active_track: str) -> dict | None:
    """Return the first non-mastered topic, prioritizing active_track and ready content."""
    track = db.query(Track).filter(Track.slug == active_track).first()
    if not track:
        return None
    topics = (
        db.query(Topic)
        .join(Module, Topic.module_id == Module.id)
        .options(joinedload(Topic.progress), joinedload(Topic.module))
        .filter(Module.track_id == track.id)
        .order_by(Topic.content_ready.desc(), Module.order_index.asc(), Topic.order_index.asc())
        .all()
    )
    for t in topics:
        status = t.progress.status if t.progress else MasteryStatus.NOT_STARTED
        if status != MasteryStatus.MASTERED:
            return {
                "topic_slug": t.slug,
                "topic_title": t.title,
                "module_slug": t.module.slug,
                "module_code": t.module.code,
                "module_title": t.module.title,
                "track_slug": active_track,
                "status": status,
                "content_ready": t.content_ready,
                "estimated_minutes": t.estimated_minutes,
            }
    return None


def get_dashboard_summary(db: Session) -> dict:
    setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
    active_track = setting.active_track if setting else "python"
    today_str = utcnow().strftime("%Y-%m-%d")

    python_stats = compute_track_stats(db, "python")
    dsa_stats = compute_track_stats(db, "dsa")

    today_minutes = (
        db.query(func.coalesce(func.sum(StudySession.duration_seconds), 0))
        .filter(StudySession.study_date == today_str)
        .scalar()
        or 0
    ) // 60
    today_actions = (
        db.query(func.coalesce(func.sum(StudySession.actions_count), 0))
        .filter(StudySession.study_date == today_str)
        .scalar()
        or 0
    )
    now_utc = utcnow()
    today_start = now_utc.replace(hour=0, minute=0, second=0, microsecond=0)
    tomorrow_start = today_start + timedelta(days=1)
    today_accepted_problems = (
        db.query(func.count(func.distinct(Submission.problem_id)))
        .filter(
            Submission.is_accepted.is_(True),
            Submission.problem_id.is_not(None),
            Submission.created_at >= today_start,
            Submission.created_at < tomorrow_start,
        )
        .scalar()
        or 0
    )

    total_problems = db.query(func.count(Problem.id)).scalar() or 0
    solved_problems = (
        db.query(func.count(func.distinct(Submission.problem_id)))
        .filter(Submission.is_accepted.is_(True), Submission.problem_id.is_not(None))
        .scalar()
        or 0
    )

    recent_sessions = (
        db.query(StudySession).order_by(StudySession.created_at.desc()).limit(6).all()
    )

    upcoming_revisions = (
        db.query(RevisionItem)
        .order_by(RevisionItem.priority_boost.desc(), RevisionItem.due_at.asc())
        .limit(5)
        .all()
    )

    now = utcnow()
    revisions_payload = [
        {
            "id": r.id,
            "entity_type": r.entity_type,
            "title": r.title,
            "track_slug": r.track_slug,
            "due_at": r.due_at.isoformat(),
            "priority_boost": r.priority_boost,
            "is_overdue": r.due_at.replace(tzinfo=UTC) <= now if r.due_at.tzinfo is None else r.due_at <= now,
        }
        for r in upcoming_revisions
    ]

    weak_progress = (
        db.query(TopicProgress)
        .options(joinedload(TopicProgress.topic).joinedload(Topic.module))
        .filter(
            (TopicProgress.status == MasteryStatus.NEEDS_REVISION)
            | (TopicProgress.failed_attempts > 0)
        )
        .order_by(TopicProgress.failed_attempts.desc(), TopicProgress.updated_at.desc())
        .limit(5)
        .all()
    )
    weakest_topics = [
        {
            "topic_slug": tp.topic.slug,
            "topic_title": tp.topic.title,
            "module_code": tp.topic.module.code,
            "status": tp.status,
            "failed_attempts": tp.failed_attempts,
            "best_assessment_score": tp.best_assessment_score,
        }
        for tp in weak_progress
        if tp.topic and tp.topic.module
    ]

    checklist_total = db.query(func.count(ChecklistItem.id)).scalar() or 0
    checklist_checked = (
        db.query(func.count(ChecklistItem.id)).filter(ChecklistItem.checked.is_(True)).scalar() or 0
    )
    mini_projects_total = db.query(func.count(MiniProject.id)).scalar() or 0
    mini_projects_mastered = (
        db.query(func.count(MiniProject.id))
        .filter(MiniProject.status == MasteryStatus.MASTERED)
        .scalar()
        or 0
    )
    career_total = db.query(func.count(CareerItem.id)).filter(CareerItem.item_type == "track").scalar() or 0
    career_mastered = (
        db.query(func.count(CareerItem.id))
        .filter(CareerItem.item_type == "track", CareerItem.status == MasteryStatus.MASTERED)
        .scalar()
        or 0
    )
    unresolved_mistakes = (
        db.query(func.count(Mistake.id)).filter(Mistake.resolved.is_(False)).scalar() or 0
    )

    return {
        "active_track": active_track,
        "target_company": setting.preferred_target_company if setting else "Google Software Engineer (SWE)",
        "streak_days": compute_streak_days(db),
        "python_progress": python_stats,
        "dsa_progress": dsa_stats,
        "problems": {
            "total": total_problems,
            "solved": solved_problems,
        },
        "checklist": {"total": checklist_total, "checked": checklist_checked},
        "mini_projects": {"total": mini_projects_total, "mastered": mini_projects_mastered},
        "career_tracks": {"total": career_total, "mastered": career_mastered},
        "unresolved_mistakes": unresolved_mistakes,
        "daily_target": {
            "lesson_target": setting.daily_lesson_target if setting else 1,
            "problem_target": setting.daily_problem_target if setting else 2,
            "minutes_target": setting.daily_minutes_target if setting else 60,
            "minutes_today": int(today_minutes),
            "actions_today": int(today_actions),
            "problems_solved_today": int(today_accepted_problems),
        },
        "recent_activity": [
            {
                "id": s.id,
                "study_date": s.study_date,
                "section": s.section,
                "summary": s.summary,
                "duration_seconds": s.duration_seconds,
                "created_at": s.created_at.isoformat(),
            }
            for s in recent_sessions
        ],
        "upcoming_revisions": revisions_payload,
        "weakest_topics": weakest_topics,
        "recommended_next_lesson": get_recommended_next_topic(db, active_track),
    }


def get_analytics_summary(db: Session) -> dict:
    python_stats = compute_track_stats(db, "python")
    dsa_stats = compute_track_stats(db, "dsa")

    all_topics = db.query(Topic).options(joinedload(Topic.progress)).all()
    state_distribution = {s: 0 for s in MasteryStatus.ALL}
    total_time_seconds = 0
    total_independent_solves = 0
    total_hints_used = 0
    total_failed_attempts = 0
    for t in all_topics:
        if t.progress:
            state_distribution[t.progress.status] = state_distribution.get(t.progress.status, 0) + 1
            total_time_seconds += t.progress.time_spent_seconds
            total_independent_solves += t.progress.independent_solves
            total_hints_used += t.progress.hints_used
            total_failed_attempts += t.progress.failed_attempts
        else:
            state_distribution[MasteryStatus.NOT_STARTED] += 1

    # Module-level breakdown (Python + DSA)
    modules = (
        db.query(Module)
        .options(joinedload(Module.track), joinedload(Module.topics).joinedload(Topic.progress))
        .order_by(Module.track_id.asc(), Module.order_index.asc())
        .all()
    )
    module_breakdown = []
    for m in modules:
        total = len(m.topics)
        mastered = sum(1 for t in m.topics if t.progress and t.progress.status == MasteryStatus.MASTERED)
        module_breakdown.append(
            {
                "track_slug": m.track.slug if m.track else "",
                "slug": m.slug,
                "code": m.code,
                "title": m.title,
                "category": m.category,
                "total": total,
                "mastered": mastered,
                "percent": round((mastered / total) * 100, 1) if total else 0.0,
                "content_ready": m.content_ready,
            }
        )

    mistake_rows = (
        db.query(Mistake.category, func.count(Mistake.id))
        .group_by(Mistake.category)
        .all()
    )
    mistakes_by_category = [{"category": cat, "count": cnt} for cat, cnt in mistake_rows]

    # Last 14 days activity
    today = utcnow().date()
    start_date = (today - timedelta(days=13)).isoformat()
    daily_rows = (
        db.query(
            StudySession.study_date,
            func.coalesce(func.sum(StudySession.duration_seconds), 0),
            func.coalesce(func.sum(StudySession.actions_count), 0),
        )
        .filter(StudySession.study_date >= start_date)
        .group_by(StudySession.study_date)
        .all()
    )
    daily_map = {d: (secs, acts) for d, secs, acts in daily_rows}
    activity_14d = []
    for offset in range(13, -1, -1):
        d_str = (today - timedelta(days=offset)).isoformat()
        secs, acts = daily_map.get(d_str, (0, 0))
        activity_14d.append({"date": d_str, "minutes": secs // 60, "actions": int(acts)})

    # Category-level rollup per track (e.g. Python: foundations, oop, stdlib, runtime)
    cat_agg: dict[tuple[str, str], dict] = {}
    for mb in module_breakdown:
        key = (mb["track_slug"], mb["category"])
        entry = cat_agg.setdefault(
            key, {"track_slug": mb["track_slug"], "category": mb["category"], "total": 0, "mastered": 0}
        )
        entry["total"] += mb["total"]
        entry["mastered"] += mb["mastered"]
    category_breakdown = [
        {
            **v,
            "percent": round((v["mastered"] / v["total"]) * 100, 1) if v["total"] else 0.0,
        }
        for v in cat_agg.values()
    ]

    # Problem accuracy by difficulty & independent vs hinted ratio
    problems_all = db.query(Problem).all()
    subs_all = db.query(Submission).filter(Submission.problem_id.is_not(None)).all()
    prob_diff = {p.id: p.difficulty for p in problems_all}
    diff_stats: dict[str, dict] = {
        d: {"difficulty": d, "total_problems": 0, "solved_problems": 0, "attempts": 0, "accepted": 0, "accuracy_percent": 0.0}
        for d in ("easy", "medium", "hard")
    }
    for p in problems_all:
        if p.difficulty in diff_stats:
            diff_stats[p.difficulty]["total_problems"] += 1
    solved_by_diff: dict[str, set[int]] = {"easy": set(), "medium": set(), "hard": set()}
    indep_accepted = 0
    hinted_accepted = 0
    for s in subs_all:
        d = prob_diff.get(s.problem_id)
        if d in diff_stats:
            diff_stats[d]["attempts"] += 1
            if s.is_accepted:
                diff_stats[d]["accepted"] += 1
                solved_by_diff[d].add(s.problem_id)
                if s.used_hint:
                    hinted_accepted += 1
                else:
                    indep_accepted += 1
    for d in ("easy", "medium", "hard"):
        diff_stats[d]["solved_problems"] = len(solved_by_diff[d])
        att = diff_stats[d]["attempts"]
        diff_stats[d]["accuracy_percent"] = round((diff_stats[d]["accepted"] / att) * 100, 1) if att else 0.0

    # Weakest topics list
    weak_rows = (
        db.query(TopicProgress)
        .options(joinedload(TopicProgress.topic).joinedload(Topic.module))
        .filter(
            (TopicProgress.status == MasteryStatus.NEEDS_REVISION)
            | (TopicProgress.failed_attempts > 0)
        )
        .order_by(TopicProgress.failed_attempts.desc(), TopicProgress.best_assessment_score.asc())
        .limit(10)
        .all()
    )
    weakest_topics = [
        {
            "topic_slug": tp.topic.slug,
            "topic_title": tp.topic.title,
            "module_code": tp.topic.module.code,
            "track_slug": tp.topic.module.track.slug if tp.topic.module and tp.topic.module.track else "",
            "status": tp.status,
            "failed_attempts": tp.failed_attempts,
            "best_assessment_score": tp.best_assessment_score,
        }
        for tp in weak_rows
        if tp.topic and tp.topic.module
    ]

    return {
        "streak_days": compute_streak_days(db),
        "total_time_minutes": total_time_seconds // 60,
        "independent_solves": total_independent_solves,
        "hints_used": total_hints_used,
        "failed_attempts": total_failed_attempts,
        "python": python_stats,
        "dsa": dsa_stats,
        "state_distribution": state_distribution,
        "module_breakdown": module_breakdown,
        "category_breakdown": category_breakdown,
        "difficulty_stats": list(diff_stats.values()),
        "submission_ratio": {
            "independent_accepted": indep_accepted,
            "hinted_accepted": hinted_accepted,
            "total_attempts": len(subs_all),
        },
        "weakest_topics": weakest_topics,
        "mistakes_by_category": mistakes_by_category,
        "activity_14d": activity_14d,
    }
