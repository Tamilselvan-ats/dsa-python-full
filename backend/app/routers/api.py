from datetime import UTC, datetime, timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload

from app.config import settings
from app.content.python.registry import (
    APPENDIX_INDEX,
    MINI_PROJECT_CONTENT,
    OFFICIAL_DOCS_LINKS,
)
from app.database import get_db
from app.models import (
    AIConversation,
    AppSetting,
    AssessmentAttempt,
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
    UserNote,
)
from app.schemas import (
    CareerItemOut,
    CareerItemUpdateIn,
    ChecklistItemOut,
    ChecklistToggleIn,
    ImportBackupIn,
    ManualRevisionCreateIn,
    MiniProjectOut,
    MiniProjectUpdateIn,
    MistakeCreateIn,
    MistakeOut,
    MistakeUpdateIn,
    ModuleDetailOut,
    ModuleSummaryOut,
    ProblemDetailOut,
    ProblemSummaryOut,
    RevisionItemOut,
    SettingsOut,
    SettingsUpdateIn,
    SubmissionCreateIn,
    SubmissionOut,
    TopicAssessIn,
    TopicDetailOut,
    TopicProgressOut,
    TopicProgressUpdateIn,
    TopicSummaryOut,
    TrackOut,
    TutorChatIn,
)
from app.services.ai_tutor import MENTOR_MODES, MODE_MAP, generate_tutor_reply
from app.services.analytics_service import (
    get_analytics_summary,
    get_dashboard_summary,
)
from app.services.mastery_engine import (
    apply_progress_update,
    apply_revision_rating,
    evaluate_mastery_eligibility,
    get_or_create_progress,
    schedule_initial_revision,
)

router = APIRouter()


def _serialize_progress(tp: TopicProgress | None) -> TopicProgressOut:
    if tp is None:
        return TopicProgressOut(status=MasteryStatus.NOT_STARTED)
    return TopicProgressOut(
        status=tp.status,
        completed_steps=list(tp.completed_steps or []),
        best_assessment_score=tp.best_assessment_score,
        independent_solves=tp.independent_solves,
        hints_used=tp.hints_used,
        failed_attempts=tp.failed_attempts,
        time_spent_seconds=tp.time_spent_seconds,
        last_studied_at=tp.last_studied_at,
        mastered_at=tp.mastered_at,
    )


def _serialize_topic_summary(t: Topic) -> TopicSummaryOut:
    return TopicSummaryOut(
        id=t.id,
        slug=t.slug,
        order_index=t.order_index,
        title=t.title,
        summary=t.summary,
        source_ref=t.source_ref,
        content_ready=t.content_ready,
        estimated_minutes=t.estimated_minutes,
        progress=_serialize_progress(t.progress),
    )


def _serialize_module_summary(m: Module) -> ModuleSummaryOut:
    topics = m.topics or []
    total = len(topics)
    mastered = sum(1 for t in topics if t.progress and t.progress.status == MasteryStatus.MASTERED)
    in_prog = sum(
        1
        for t in topics
        if t.progress and t.progress.status in (MasteryStatus.IN_PROGRESS, MasteryStatus.PRACTICING)
    )
    needs_rev = sum(
        1 for t in topics if t.progress and t.progress.status == MasteryStatus.NEEDS_REVISION
    )
    pct = round((mastered / total) * 100, 1) if total else 0.0
    return ModuleSummaryOut(
        id=m.id,
        slug=m.slug,
        order_index=m.order_index,
        code=m.code,
        title=m.title,
        summary=m.summary,
        category=m.category,
        level=m.level,
        source_ref=m.source_ref,
        content_ready=m.content_ready,
        planned_topics=list(m.planned_topics or []),
        topic_count=total,
        mastered_count=mastered,
        in_progress_count=in_prog,
        needs_revision_count=needs_rev,
        progress_percent=pct,
    )


@router.get("/health")
def health_check(db: Session = Depends(get_db)) -> dict[str, Any]:
    track_count = db.query(Track).count()
    return {
        "status": "ok",
        "service": settings.app_name,
        "tracks_loaded": track_count,
        "ai_default_configured": settings.provider_configured(),
    }


@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)) -> dict[str, Any]:
    return get_dashboard_summary(db)


@router.get("/tracks", response_model=list[TrackOut])
def list_tracks(db: Session = Depends(get_db)) -> list[TrackOut]:
    tracks = (
        db.query(Track)
        .options(
            joinedload(Track.modules)
            .joinedload(Module.topics)
            .joinedload(Topic.progress)
        )
        .order_by(Track.order_index.asc())
        .all()
    )
    result: list[TrackOut] = []
    for tr in tracks:
        modules = tr.modules or []
        topics = [t for m in modules for t in (m.topics or [])]
        mastered = sum(1 for t in topics if t.progress and t.progress.status == MasteryStatus.MASTERED)
        pct = round((mastered / len(topics)) * 100, 1) if topics else 0.0
        result.append(
            TrackOut(
                slug=tr.slug,
                title=tr.title,
                subtitle=tr.subtitle,
                description=tr.description,
                order_index=tr.order_index,
                module_count=len(modules),
                content_ready_modules=sum(1 for m in modules if m.content_ready),
                topic_count=len(topics),
                mastered_count=mastered,
                progress_percent=pct,
            )
        )
    return result


@router.get("/tracks/{track_slug}/modules", response_model=list[ModuleSummaryOut])
def list_track_modules(track_slug: str, db: Session = Depends(get_db)) -> list[ModuleSummaryOut]:
    track = db.query(Track).filter(Track.slug == track_slug).first()
    if track is None:
        raise HTTPException(status_code=404, detail=f"Track '{track_slug}' not found")
    modules = (
        db.query(Module)
        .options(joinedload(Module.topics).joinedload(Topic.progress))
        .filter(Module.track_id == track.id)
        .order_by(Module.order_index.asc())
        .all()
    )
    return [_serialize_module_summary(m) for m in modules]


@router.get("/modules/{module_slug}", response_model=ModuleDetailOut)
def get_module(module_slug: str, db: Session = Depends(get_db)) -> ModuleDetailOut:
    module = (
        db.query(Module)
        .options(joinedload(Module.track), joinedload(Module.topics).joinedload(Topic.progress))
        .filter(Module.slug == module_slug)
        .first()
    )
    if module is None:
        raise HTTPException(status_code=404, detail=f"Module '{module_slug}' not found")
    summary = _serialize_module_summary(module)
    return ModuleDetailOut(
        **summary.model_dump(),
        track_slug=module.track.slug if module.track else "",
        topics=[_serialize_topic_summary(t) for t in sorted(module.topics, key=lambda x: x.order_index)],
    )


def _sanitize_topic_content(content: dict[str, Any]) -> dict[str, Any]:
    """Strip assessment answer_index so grading happens strictly server-side."""
    safe = dict(content or {})
    if "assessment_items" in safe and isinstance(safe["assessment_items"], list):
        safe["assessment_items"] = [
            {k: v for k, v in item.items() if k not in ("answer_index", "explanation")}
            for item in safe["assessment_items"]
        ]
    return safe


def _refresh_checklist_evidence(db: Session, module: Module) -> None:
    topics = db.query(Topic).options(joinedload(Topic.progress)).filter(Topic.module_id == module.id).all()
    all_mastered = bool(topics) and all(
        t.progress is not None and t.progress.status == MasteryStatus.MASTERED for t in topics
    )
    if all_mastered:
        items = db.query(ChecklistItem).filter(ChecklistItem.linked_module_slug == module.slug).all()
        for item in items:
            item.verified_by_evidence = True
            item.checked = True


@router.get("/topics/{topic_slug}", response_model=TopicDetailOut)
def get_topic(topic_slug: str, db: Session = Depends(get_db)) -> TopicDetailOut:
    topic = (
        db.query(Topic)
        .options(joinedload(Topic.module).joinedload(Module.track), joinedload(Topic.progress))
        .filter(Topic.slug == topic_slug)
        .first()
    )
    if topic is None:
        raise HTTPException(status_code=404, detail=f"Topic '{topic_slug}' not found")
    return TopicDetailOut(
        **_serialize_topic_summary(topic).model_dump(),
        module_slug=topic.module.slug,
        module_title=topic.module.title,
        track_slug=topic.module.track.slug,
        requires_coding_evidence=topic.requires_coding_evidence,
        content=_sanitize_topic_content(topic.content or {}),
    )


@router.post("/topics/{topic_slug}/assess")
def assess_topic(
    topic_slug: str,
    payload: TopicAssessIn,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Server-side mastery assessment grading with mistake logging and revision scheduling."""
    topic = (
        db.query(Topic)
        .options(joinedload(Topic.module).joinedload(Module.track), joinedload(Topic.progress))
        .filter(Topic.slug == topic_slug)
        .first()
    )
    if topic is None:
        raise HTTPException(status_code=404, detail=f"Topic '{topic_slug}' not found")

    questions = (topic.content or {}).get("assessment_items") or []
    if not questions:
        raise HTTPException(status_code=400, detail="This topic does not have assessment questions yet.")

    correct = 0
    results: list[dict[str, Any]] = []
    now = datetime.now(UTC)

    for q in questions:
        qid = q["id"]
        chosen = payload.answers.get(qid)
        expected = q["answer_index"]
        is_correct = chosen == expected
        if is_correct:
            correct += 1
        else:
            db.add(
                Mistake(
                    topic_id=topic.id,
                    category=q.get("type", "concept"),
                    description=f"[{topic.title}] Missed: {q['prompt'].splitlines()[0][:180]}",
                    fix_note=q.get("explanation", ""),
                    resolved=False,
                )
            )
        results.append(
            {
                "id": qid,
                "chosen": chosen,
                "correct_index": expected,
                "is_correct": is_correct,
                "explanation": q.get("explanation", ""),
            }
        )

    total = len(questions)
    score_pct = round((correct / total) * 100.0, 1)
    passed = score_pct >= 80.0

    db.add(
        AssessmentAttempt(
            topic_id=topic.id,
            score_percent=score_pct,
            correct_count=correct,
            total_count=total,
            answers=results,
            passed=passed,
        )
    )

    progress = get_or_create_progress(db, topic)
    progress.best_assessment_score = max(progress.best_assessment_score or 0.0, score_pct)
    progress.time_spent_seconds += max(0, payload.time_spent_seconds)
    progress.last_studied_at = now
    steps = list(progress.completed_steps or [])
    if "assessment" not in steps:
        steps.append("assessment")
        progress.completed_steps = steps

    mastery_granted = False
    if passed:
        eligible, blockers = evaluate_mastery_eligibility(topic, progress)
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
                progress.status = MasteryStatus.PRACTICING
    else:
        progress.failed_attempts += 1
        if score_pct < 70.0 and progress.status != MasteryStatus.MASTERED:
            progress.status = MasteryStatus.NEEDS_REVISION
        schedule_initial_revision(db, topic, interval_days=1, priority_boost=2)
        blockers = [f"Assessment score {score_pct}% is below the 80% mastery threshold."]

    db.add(
        StudySession(
            study_date=now.strftime("%Y-%m-%d"),
            section=topic.module.track.slug if topic.module and topic.module.track else "python",
            duration_seconds=max(0, payload.time_spent_seconds),
            actions_count=1,
            summary=f"Assessment ({score_pct}%): {topic.title}",
        )
    )

    if mastery_granted and topic.module:
        _refresh_checklist_evidence(db, topic.module)

    db.commit()
    db.refresh(progress)
    return {
        "topic_slug": topic.slug,
        "score_percent": score_pct,
        "correct_count": correct,
        "total_count": total,
        "passed": passed,
        "mastery_granted": mastery_granted,
        "mastery_blockers": blockers,
        "results": results,
        "progress": _serialize_progress(progress).model_dump(),
    }


@router.post("/topics/{topic_slug}/progress")
def update_topic_progress(
    topic_slug: str,
    payload: TopicProgressUpdateIn,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    topic = (
        db.query(Topic)
        .options(joinedload(Topic.module).joinedload(Module.track), joinedload(Topic.progress))
        .filter(Topic.slug == topic_slug)
        .first()
    )
    if topic is None:
        raise HTTPException(status_code=404, detail=f"Topic '{topic_slug}' not found")

    progress, mastery_granted, blockers = apply_progress_update(
        db,
        topic,
        completed_step=payload.completed_step,
        time_spent_seconds=payload.time_spent_seconds,
        independent_solve_delta=payload.independent_solve_delta,
        hints_used_delta=payload.hints_used_delta,
        failed_attempt_delta=payload.failed_attempt_delta,
        request_mastery=payload.request_mastery,
    )
    if mastery_granted and topic.module:
        _refresh_checklist_evidence(db, topic.module)
        db.commit()
    eligible, eligibility_reasons = evaluate_mastery_eligibility(topic, progress)
    return {
        "topic_slug": topic.slug,
        "progress": _serialize_progress(progress).model_dump(),
        "mastery_granted": mastery_granted,
        "mastery_eligible": eligible,
        "mastery_blockers": blockers if payload.request_mastery else eligibility_reasons,
    }


@router.get("/python/mini-projects", response_model=list[MiniProjectOut])
def list_mini_projects(db: Session = Depends(get_db)) -> list[MiniProjectOut]:
    items = db.query(MiniProject).order_by(MiniProject.order_index.asc()).all()
    return [
        MiniProjectOut(
            slug=mp.slug,
            order_index=mp.order_index,
            title=mp.title,
            summary=mp.summary,
            concepts_used=list(mp.concepts_used or []),
            requirements=list(mp.requirements or []),
            starter_code=mp.starter_code,
            submitted_code=mp.submitted_code or "",
            reference_solution=MINI_PROJECT_CONTENT.get(mp.slug, {}).get("reference_solution", ""),
            status=mp.status,
            content_ready=mp.content_ready,
        )
        for mp in items
    ]


@router.put("/python/mini-projects/{slug}", response_model=MiniProjectOut)
def update_mini_project(
    slug: str, payload: MiniProjectUpdateIn, db: Session = Depends(get_db)
) -> MiniProjectOut:
    mp = db.query(MiniProject).filter(MiniProject.slug == slug).first()
    if mp is None:
        raise HTTPException(status_code=404, detail="Mini-project not found")
    if payload.submitted_code is not None:
        mp.submitted_code = payload.submitted_code
        if mp.status == MasteryStatus.NOT_STARTED and payload.submitted_code.strip():
            mp.status = MasteryStatus.IN_PROGRESS
    if payload.status is not None:
        if payload.status not in MasteryStatus.ALL:
            raise HTTPException(status_code=400, detail="Invalid mastery status")
        mp.status = payload.status
    db.commit()
    db.refresh(mp)
    return MiniProjectOut(
        slug=mp.slug,
        order_index=mp.order_index,
        title=mp.title,
        summary=mp.summary,
        concepts_used=list(mp.concepts_used or []),
        requirements=list(mp.requirements or []),
        starter_code=mp.starter_code,
        submitted_code=mp.submitted_code or "",
        reference_solution=MINI_PROJECT_CONTENT.get(mp.slug, {}).get("reference_solution", ""),
        status=mp.status,
        content_ready=mp.content_ready,
    )


@router.get("/python/appendix")
def get_python_appendix() -> dict[str, Any]:
    return {
        "module_index": APPENDIX_INDEX,
        "official_links": OFFICIAL_DOCS_LINKS,
    }


@router.get("/python/checklist", response_model=list[ChecklistItemOut])
def list_checklist(db: Session = Depends(get_db)) -> list[ChecklistItemOut]:
    items = db.query(ChecklistItem).order_by(ChecklistItem.order_index.asc()).all()
    return [
        ChecklistItemOut(
            slug=c.slug,
            group_name=c.group_name,
            order_index=c.order_index,
            label=c.label,
            linked_module_slug=c.linked_module_slug,
            checked=c.checked,
            verified_by_evidence=c.verified_by_evidence,
        )
        for c in items
    ]


@router.patch("/python/checklist/{slug}", response_model=ChecklistItemOut)
def toggle_checklist_item(
    slug: str, payload: ChecklistToggleIn, db: Session = Depends(get_db)
) -> ChecklistItemOut:
    item = db.query(ChecklistItem).filter(ChecklistItem.slug == slug).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Checklist item not found")
    item.checked = payload.checked
    db.commit()
    db.refresh(item)
    return ChecklistItemOut(
        slug=item.slug,
        group_name=item.group_name,
        order_index=item.order_index,
        label=item.label,
        linked_module_slug=item.linked_module_slug,
        checked=item.checked,
        verified_by_evidence=item.verified_by_evidence,
    )


@router.get("/problems", response_model=list[ProblemSummaryOut])
def list_problems(
    difficulty: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[ProblemSummaryOut]:
    q = db.query(Problem)
    if difficulty and difficulty in ("easy", "medium", "hard"):
        q = q.filter(Problem.difficulty == difficulty)
    problems = q.order_by(Problem.id.asc()).all()
    solved_ids = {
        r[0]
        for r in db.query(Submission.problem_id)
        .filter(Submission.is_accepted.is_(True), Submission.problem_id.is_not(None))
        .all()
    }
    attempted_ids = {
        r[0]
        for r in db.query(Submission.problem_id)
        .filter(Submission.problem_id.is_not(None))
        .all()
    }
    out: list[ProblemSummaryOut] = []
    for p in problems:
        if tag and tag.lower() not in [t.lower() for t in (p.topic_tags or []) + (p.pattern_tags or [])]:
            continue
        out.append(
            ProblemSummaryOut(
                slug=p.slug,
                title=p.title,
                difficulty=p.difficulty,
                topic_tags=list(p.topic_tags or []),
                pattern_tags=list(p.pattern_tags or []),
                source_type=p.source_type,
                linked_module_slug=p.linked_module_slug,
                solved=p.id in solved_ids,
                attempted=p.id in attempted_ids,
            )
        )
    return out


@router.get("/problems/{slug}", response_model=ProblemDetailOut)
def get_problem(slug: str, db: Session = Depends(get_db)) -> ProblemDetailOut:
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    solved = (
        db.query(Submission)
        .filter(Submission.problem_id == p.id, Submission.is_accepted.is_(True))
        .first()
        is not None
    )
    attempted = (
        db.query(Submission).filter(Submission.problem_id == p.id).first() is not None
    )
    visible_tests = [tc for tc in (p.test_cases or []) if not tc.get("hidden", False)]
    return ProblemDetailOut(
        slug=p.slug,
        title=p.title,
        difficulty=p.difficulty,
        topic_tags=list(p.topic_tags or []),
        pattern_tags=list(p.pattern_tags or []),
        source_type=p.source_type,
        linked_module_slug=p.linked_module_slug,
        solved=solved,
        attempted=attempted,
        description=p.description,
        input_format=p.input_format,
        output_format=p.output_format,
        constraints=list(p.constraints or []),
        examples=list(p.examples or []),
        starter_code=p.starter_code,
        test_cases=visible_tests,
        hints=list(p.hints or []),
        time_complexity=p.time_complexity,
        space_complexity=p.space_complexity,
        edge_cases=list(p.edge_cases or []),
        external_links=list(p.external_links or []),
    )


@router.get("/problems/{slug}/solutions")
def get_problem_solutions(slug: str, db: Session = Depends(get_db)) -> dict[str, Any]:
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    return {
        "slug": p.slug,
        "brute_force_solution": p.brute_force_solution or {},
        "optimal_solution": p.optimal_solution or {},
        "time_complexity": p.time_complexity,
        "space_complexity": p.space_complexity,
    }


@router.get("/problems/{slug}/note")
def get_problem_note(slug: str, db: Session = Depends(get_db)) -> dict[str, Any]:
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    note = (
        db.query(UserNote)
        .filter(UserNote.entity_type == "problem", UserNote.entity_id == p.id)
        .first()
    )
    return {"slug": p.slug, "body": note.body if note else ""}


@router.put("/problems/{slug}/note")
def save_problem_note(
    slug: str, payload: dict[str, str], db: Session = Depends(get_db)
) -> dict[str, Any]:
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    body = str(payload.get("body", ""))
    note = (
        db.query(UserNote)
        .filter(UserNote.entity_type == "problem", UserNote.entity_id == p.id)
        .first()
    )
    if note is None:
        note = UserNote(entity_type="problem", entity_id=p.id, body=body)
        db.add(note)
    else:
        note.body = body
    db.commit()
    return {"slug": p.slug, "body": note.body}


@router.get("/problems/{slug}/test-bundle")
def get_problem_test_bundle(slug: str, db: Session = Depends(get_db)) -> dict[str, Any]:
    """Return full test suite (visible + hidden) strictly for isolated browser Pyodide grading."""
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    return {"slug": p.slug, "test_cases": list(p.test_cases or [])}


@router.get("/problems/{slug}/submissions", response_model=list[SubmissionOut])
def list_problem_submissions(slug: str, db: Session = Depends(get_db)) -> list[SubmissionOut]:
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    rows = (
        db.query(Submission)
        .filter(Submission.problem_id == p.id)
        .order_by(Submission.created_at.desc())
        .limit(20)
        .all()
    )
    return [
        SubmissionOut(
            id=r.id,
            passed_count=r.passed_count,
            total_count=r.total_count,
            failed_case_summary=r.failed_case_summary,
            execution_ms=r.execution_ms,
            used_hint=r.used_hint,
            hints_count=r.hints_count,
            submitted_time_complexity=r.submitted_time_complexity,
            submitted_space_complexity=r.submitted_space_complexity,
            is_accepted=r.is_accepted,
            created_at=r.created_at,
        )
        for r in rows
    ]


@router.post("/problems/{slug}/submissions", response_model=SubmissionOut)
def create_problem_submission(
    slug: str, payload: SubmissionCreateIn, db: Session = Depends(get_db)
) -> SubmissionOut:
    """Persist Pyodide-evaluated submission and update streaks, mistakes, and spaced revision."""
    p = db.query(Problem).filter(Problem.slug == slug).first()
    if p is None:
        raise HTTPException(status_code=404, detail="Problem not found")

    is_accepted = payload.total_count > 0 and payload.passed_count == payload.total_count
    now = datetime.now(UTC)

    sub = Submission(
        problem_id=p.id,
        code=payload.code,
        passed_count=payload.passed_count,
        total_count=payload.total_count,
        failed_case_summary=payload.failed_case_summary,
        execution_ms=payload.execution_ms,
        used_hint=payload.used_hint or payload.hints_count > 0,
        hints_count=payload.hints_count,
        submitted_time_complexity=payload.submitted_time_complexity,
        submitted_space_complexity=payload.submitted_space_complexity,
        is_accepted=is_accepted,
        created_at=now,
    )
    db.add(sub)

    # Record study session for streaks & daily problem target
    db.add(
        StudySession(
            study_date=now.strftime("%Y-%m-%d"),
            section="practice",
            duration_seconds=300 if is_accepted else 120,
            actions_count=1,
            summary=f"{'Solved' if is_accepted else 'Attempted'}: {p.title} ({payload.passed_count}/{payload.total_count})",
        )
    )

    # Schedule spaced revision for the problem
    existing_rev = (
        db.query(RevisionItem)
        .filter(RevisionItem.entity_type == "problem", RevisionItem.entity_id == p.id)
        .first()
    )
    if existing_rev is None:
        db.add(
            RevisionItem(
                entity_type="problem",
                entity_id=p.id,
                title=p.title,
                track_slug="dsa",
                interval_days=3 if is_accepted and not sub.used_hint else 1,
                repetitions=1 if is_accepted else 0,
                ease_factor=2.5,
                priority_boost=0 if is_accepted else 2,
                due_at=now,
            )
        )
    elif not is_accepted:
        existing_rev.priority_boost = min(5, existing_rev.priority_boost + 1)
        existing_rev.due_at = now

    # Log failure to mistakes table
    if not is_accepted:
        db.add(
            Mistake(
                problem_id=p.id,
                category="coding-test-failure",
                description=f"[{p.title}] Passed {payload.passed_count}/{payload.total_count} tests.",
                fix_note=payload.failed_case_summary or "Review edge cases and constraints.",
                resolved=False,
            )
        )

    # Update linked module's first topic progress counters gently (never auto-master)
    if p.linked_module_slug:
        mod = db.query(Module).filter(Module.slug == p.linked_module_slug).first()
        if mod:
            first_topic = (
                db.query(Topic)
                .options(joinedload(Topic.progress))
                .filter(Topic.module_id == mod.id)
                .order_by(Topic.order_index.asc())
                .first()
            )
            if first_topic:
                tp = get_or_create_progress(db, first_topic)
                if is_accepted and not sub.used_hint:
                    tp.independent_solves += 1
                    if tp.status == MasteryStatus.NOT_STARTED:
                        tp.status = MasteryStatus.PRACTICING
                elif is_accepted:
                    tp.hints_used += max(1, payload.hints_count)
                    if tp.status == MasteryStatus.NOT_STARTED:
                        tp.status = MasteryStatus.PRACTICING
                else:
                    tp.failed_attempts += 1
                tp.last_studied_at = now

    db.commit()
    db.refresh(sub)
    return SubmissionOut(
        id=sub.id,
        passed_count=sub.passed_count,
        total_count=sub.total_count,
        failed_case_summary=sub.failed_case_summary,
        execution_ms=sub.execution_ms,
        used_hint=sub.used_hint,
        hints_count=sub.hints_count,
        submitted_time_complexity=sub.submitted_time_complexity,
        submitted_space_complexity=sub.submitted_space_complexity,
        is_accepted=sub.is_accepted,
        created_at=sub.created_at,
    )


@router.get("/revision")
def get_revision_centre(db: Session = Depends(get_db)) -> dict[str, Any]:
    now = datetime.now(UTC)
    items = (
        db.query(RevisionItem)
        .order_by(RevisionItem.priority_boost.desc(), RevisionItem.due_at.asc())
        .all()
    )
    serialized: list[RevisionItemOut] = []
    for r in items:
        due = r.due_at.replace(tzinfo=UTC) if r.due_at.tzinfo is None else r.due_at
        serialized.append(
            RevisionItemOut(
                id=r.id,
                entity_type=r.entity_type,
                entity_id=r.entity_id,
                title=r.title,
                track_slug=r.track_slug,
                ease_factor=r.ease_factor,
                interval_days=r.interval_days,
                repetitions=r.repetitions,
                priority_boost=r.priority_boost,
                due_at=r.due_at,
                last_reviewed_at=r.last_reviewed_at,
                last_rating=r.last_rating,
                is_overdue=due <= now,
            )
        )
    mistakes = (
        db.query(Mistake)
        .order_by(Mistake.resolved.asc(), Mistake.created_at.desc())
        .limit(50)
        .all()
    )
    return {
        "queue": [s.model_dump() for s in serialized],
        "overdue_count": sum(1 for s in serialized if s.is_overdue),
        "mistakes": [
            MistakeOut(
                id=m.id,
                topic_id=m.topic_id,
                problem_id=m.problem_id,
                category=m.category,
                description=m.description,
                fix_note=m.fix_note,
                resolved=m.resolved,
                created_at=m.created_at,
            ).model_dump()
            for m in mistakes
        ],
    }


@router.post("/revision/{item_id}/review")
def review_revision_item(
    item_id: int, rating: int = Query(ge=1, le=4), db: Session = Depends(get_db)
) -> dict[str, Any]:
    item = db.query(RevisionItem).filter(RevisionItem.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Revision item not found")
    updated = apply_revision_rating(db, item, rating)
    return {
        "id": updated.id,
        "interval_days": updated.interval_days,
        "due_at": updated.due_at.isoformat(),
        "ease_factor": updated.ease_factor,
        "repetitions": updated.repetitions,
    }


@router.post("/revision/manual", response_model=RevisionItemOut)
def create_manual_revision(
    payload: ManualRevisionCreateIn, db: Session = Depends(get_db)
) -> RevisionItemOut:
    now = datetime.now(UTC)
    due = now + timedelta(days=payload.due_in_days)
    # Generate a unique synthetic negative/timestamp entity_id for manual items
    max_manual = (
        db.query(RevisionItem.entity_id)
        .filter(RevisionItem.entity_type == "manual")
        .order_by(RevisionItem.entity_id.desc())
        .first()
    )
    next_id = (max_manual[0] + 1) if max_manual else 1
    item = RevisionItem(
        entity_type="manual",
        entity_id=next_id,
        title=payload.title.strip(),
        track_slug=payload.track_slug,
        ease_factor=2.5,
        interval_days=max(1, payload.due_in_days),
        repetitions=0,
        priority_boost=payload.priority_boost,
        due_at=due,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return RevisionItemOut(
        id=item.id,
        entity_type=item.entity_type,
        entity_id=item.entity_id,
        title=item.title,
        track_slug=item.track_slug,
        ease_factor=item.ease_factor,
        interval_days=item.interval_days,
        repetitions=item.repetitions,
        priority_boost=item.priority_boost,
        due_at=item.due_at,
        last_reviewed_at=item.last_reviewed_at,
        last_rating=item.last_rating,
        is_overdue=due <= now,
    )


@router.delete("/revision/{item_id}")
def delete_revision_item(item_id: int, db: Session = Depends(get_db)) -> dict[str, Any]:
    item = db.query(RevisionItem).filter(RevisionItem.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Revision item not found")
    db.delete(item)
    db.commit()
    return {"deleted": True, "id": item_id}


@router.post("/revision/mistakes", response_model=MistakeOut)
def create_mistake(payload: MistakeCreateIn, db: Session = Depends(get_db)) -> MistakeOut:
    topic_id = None
    problem_id = None
    if payload.topic_slug:
        t = db.query(Topic).filter(Topic.slug == payload.topic_slug).first()
        if t:
            topic_id = t.id
    if payload.problem_slug:
        p = db.query(Problem).filter(Problem.slug == payload.problem_slug).first()
        if p:
            problem_id = p.id
    m = Mistake(
        topic_id=topic_id,
        problem_id=problem_id,
        category=payload.category.strip().lower(),
        description=payload.description.strip(),
        fix_note=payload.fix_note.strip() if payload.fix_note else None,
        resolved=False,
    )
    db.add(m)
    db.commit()
    db.refresh(m)
    return MistakeOut(
        id=m.id,
        topic_id=m.topic_id,
        problem_id=m.problem_id,
        category=m.category,
        description=m.description,
        fix_note=m.fix_note,
        resolved=m.resolved,
        created_at=m.created_at,
    )


@router.patch("/revision/mistakes/{mistake_id}", response_model=MistakeOut)
def update_mistake(
    mistake_id: int, payload: MistakeUpdateIn, db: Session = Depends(get_db)
) -> MistakeOut:
    m = db.query(Mistake).filter(Mistake.id == mistake_id).first()
    if m is None:
        raise HTTPException(status_code=404, detail="Mistake not found")
    if payload.resolved is not None:
        m.resolved = payload.resolved
    if payload.fix_note is not None:
        m.fix_note = payload.fix_note.strip() or None
    db.commit()
    db.refresh(m)
    return MistakeOut(
        id=m.id,
        topic_id=m.topic_id,
        problem_id=m.problem_id,
        category=m.category,
        description=m.description,
        fix_note=m.fix_note,
        resolved=m.resolved,
        created_at=m.created_at,
    )


@router.get("/career", response_model=list[CareerItemOut])
def list_career_items(db: Session = Depends(get_db)) -> list[CareerItemOut]:
    items = (
        db.query(CareerItem)
        .order_by(CareerItem.item_type.desc(), CareerItem.order_index.asc())
        .all()
    )
    return [
        CareerItemOut(
            slug=c.slug,
            item_type=c.item_type,
            order_index=c.order_index,
            title=c.title,
            summary=c.summary,
            subtopics=list(c.subtopics or []),
            status=c.status,
            notes=c.notes,
        )
        for c in items
    ]


@router.patch("/career/{slug}", response_model=CareerItemOut)
def update_career_item(
    slug: str, payload: CareerItemUpdateIn, db: Session = Depends(get_db)
) -> CareerItemOut:
    item = db.query(CareerItem).filter(CareerItem.slug == slug).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Career item not found")
    if payload.status is not None:
        if payload.status not in MasteryStatus.ALL:
            raise HTTPException(status_code=400, detail="Invalid mastery status")
        item.status = payload.status
    if payload.notes is not None:
        item.notes = payload.notes
    db.commit()
    db.refresh(item)
    return CareerItemOut(
        slug=item.slug,
        item_type=item.item_type,
        order_index=item.order_index,
        title=item.title,
        summary=item.summary,
        subtopics=list(item.subtopics or []),
        status=item.status,
        notes=item.notes,
    )


@router.get("/analytics")
def analytics(db: Session = Depends(get_db)) -> dict[str, Any]:
    return get_analytics_summary(db)


@router.get("/tutor/status")
def tutor_status(db: Session = Depends(get_db)) -> dict[str, Any]:
    setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
    provider_status = settings.public_provider_status()
    selected_provider = setting.ai_provider if setting else settings.ai_provider
    selected_model = setting.ai_model if setting else settings.gemini_model
    return {
        "available": settings.provider_configured(selected_provider),
        "selected_provider": selected_provider,
        "selected_model": selected_model,
        "mentor_strictness": setting.mentor_strictness if setting else "balanced",
        "key_storage": "server_env_only",
        "core_platform_works_without_ai": True,
        "interactive_chat_milestone": "Active",
        **provider_status,
    }


@router.get("/tutor/modes")
def tutor_modes() -> list[dict[str, str]]:
    return [
        {"id": m["id"], "label": m["label"], "description": m["description"]}
        for m in MENTOR_MODES
    ]


@router.get("/tutor/conversations")
def list_tutor_conversations(db: Session = Depends(get_db)) -> list[dict[str, Any]]:
    rows = (
        db.query(AIConversation)
        .order_by(AIConversation.updated_at.desc())
        .limit(30)
        .all()
    )
    out = []
    for c in rows:
        msgs = list(c.messages or [])
        preview = msgs[0]["content"][:80] if msgs else "(empty)"
        out.append(
            {
                "id": c.id,
                "mode": c.mode,
                "context_type": c.context_type,
                "context_slug": c.context_slug,
                "message_count": len(msgs),
                "preview": preview,
                "updated_at": c.updated_at.isoformat(),
            }
        )
    return out


@router.get("/tutor/conversations/{conv_id}")
def get_tutor_conversation(conv_id: int, db: Session = Depends(get_db)) -> dict[str, Any]:
    conv = db.query(AIConversation).filter(AIConversation.id == conv_id).first()
    if conv is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {
        "id": conv.id,
        "mode": conv.mode,
        "context_type": conv.context_type,
        "context_slug": conv.context_slug,
        "messages": list(conv.messages or []),
        "updated_at": conv.updated_at.isoformat(),
    }


@router.delete("/tutor/conversations/{conv_id}")
def delete_tutor_conversation(conv_id: int, db: Session = Depends(get_db)) -> dict[str, Any]:
    conv = db.query(AIConversation).filter(AIConversation.id == conv_id).first()
    if conv is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    db.delete(conv)
    db.commit()
    return {"deleted": True, "id": conv_id}


@router.post("/tutor/chat")
def tutor_chat(payload: TutorChatIn, db: Session = Depends(get_db)) -> dict[str, Any]:
    mode = payload.mode if payload.mode in MODE_MAP else "explain_simpler"

    conv: AIConversation | None = None
    if payload.conversation_id is not None:
        conv = (
            db.query(AIConversation)
            .filter(AIConversation.id == payload.conversation_id)
            .first()
        )
    if conv is None:
        conv = AIConversation(
            mode=mode,
            context_type=payload.context_type,
            context_slug=payload.context_slug,
            messages=[],
        )
        db.add(conv)
        db.flush()

    full_user_msg = payload.message.strip()
    if payload.code_snippet and payload.code_snippet.strip():
        full_user_msg += f"\n\n```python\n{payload.code_snippet.strip()}\n```"

    history_for_model = [
        {"role": m["role"], "content": m["content"]}
        for m in (conv.messages or [])
        if m.get("role") in ("user", "assistant")
    ]

    result = generate_tutor_reply(
        db,
        mode=mode,
        history=history_for_model,
        user_message=full_user_msg,
        context_type=payload.context_type or conv.context_type,
        context_slug=payload.context_slug or conv.context_slug,
    )

    now_iso = datetime.now(UTC).isoformat()
    msgs = list(conv.messages or [])
    msgs.append({"role": "user", "content": full_user_msg, "mode": mode, "created_at": now_iso})
    msgs.append(
        {
            "role": "assistant",
            "content": result["reply"],
            "mode": mode,
            "source_label": result["source_label"],
            "used_live_ai": result["used_live_ai"],
            "provider": result["provider"],
            "model": result["model"],
            "verified_curriculum_refs": result["verified_curriculum_refs"],
            "created_at": now_iso,
        }
    )
    conv.messages = msgs
    conv.mode = mode
    conv.updated_at = datetime.now(UTC)
    db.commit()
    db.refresh(conv)

    return {
        "conversation_id": conv.id,
        "mode": conv.mode,
        "messages": list(conv.messages or []),
        "latest": msgs[-1],
    }


@router.get("/settings", response_model=SettingsOut)
def get_settings(db: Session = Depends(get_db)) -> SettingsOut:
    setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
    if setting is None:
        setting = AppSetting(id=1)
        db.add(setting)
        db.commit()
        db.refresh(setting)
    return SettingsOut(
        active_track=setting.active_track,
        daily_lesson_target=setting.daily_lesson_target,
        daily_problem_target=setting.daily_problem_target,
        daily_minutes_target=setting.daily_minutes_target,
        pyodide_timeout_ms=setting.pyodide_timeout_ms,
        ai_provider=setting.ai_provider,
        ai_model=setting.ai_model,
        mentor_strictness=setting.mentor_strictness,
        preferred_target_company=setting.preferred_target_company,
    )


@router.put("/settings", response_model=SettingsOut)
def update_settings(payload: SettingsUpdateIn, db: Session = Depends(get_db)) -> SettingsOut:
    setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
    if setting is None:
        setting = AppSetting(id=1)
        db.add(setting)
    updates = payload.model_dump(exclude_none=True)
    for field, value in updates.items():
        setattr(setting, field, value)
    db.commit()
    db.refresh(setting)
    return SettingsOut(
        active_track=setting.active_track,
        daily_lesson_target=setting.daily_lesson_target,
        daily_problem_target=setting.daily_problem_target,
        daily_minutes_target=setting.daily_minutes_target,
        pyodide_timeout_ms=setting.pyodide_timeout_ms,
        ai_provider=setting.ai_provider,
        ai_model=setting.ai_model,
        mentor_strictness=setting.mentor_strictness,
        preferred_target_company=setting.preferred_target_company,
    )


@router.get("/export")
def export_progress(db: Session = Depends(get_db)) -> dict[str, Any]:
    """Export all learner progress & preferences as a portable JSON backup (zero secrets)."""
    setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
    topic_progress_rows = (
        db.query(TopicProgress).options(joinedload(TopicProgress.topic)).all()
    )
    checklist_rows = db.query(ChecklistItem).all()
    career_rows = db.query(CareerItem).all()
    session_rows = db.query(StudySession).all()
    mistake_rows = db.query(Mistake).all()
    revision_rows = db.query(RevisionItem).all()
    note_rows = db.query(UserNote).all()

    return {
        "version": 1,
        "exported_at": datetime.now(UTC).isoformat(),
        "settings": {
            "active_track": setting.active_track,
            "daily_lesson_target": setting.daily_lesson_target,
            "daily_problem_target": setting.daily_problem_target,
            "daily_minutes_target": setting.daily_minutes_target,
            "pyodide_timeout_ms": setting.pyodide_timeout_ms,
            "ai_provider": setting.ai_provider,
            "ai_model": setting.ai_model,
            "mentor_strictness": setting.mentor_strictness,
            "preferred_target_company": setting.preferred_target_company,
        }
        if setting
        else None,
        "topic_progress": [
            {
                "topic_slug": tp.topic.slug,
                "status": tp.status,
                "completed_steps": tp.completed_steps or [],
                "best_assessment_score": tp.best_assessment_score,
                "independent_solves": tp.independent_solves,
                "hints_used": tp.hints_used,
                "failed_attempts": tp.failed_attempts,
                "time_spent_seconds": tp.time_spent_seconds,
            }
            for tp in topic_progress_rows
            if tp.topic
        ],
        "checklist_items": [
            {"slug": c.slug, "checked": c.checked} for c in checklist_rows
        ],
        "career_items": [
            {"slug": c.slug, "status": c.status, "notes": c.notes} for c in career_rows
        ],
        "study_sessions": [
            {
                "study_date": s.study_date,
                "section": s.section,
                "duration_seconds": s.duration_seconds,
                "actions_count": s.actions_count,
                "summary": s.summary,
            }
            for s in session_rows
        ],
        "mistakes": [
            {
                "category": m.category,
                "description": m.description,
                "fix_note": m.fix_note,
                "resolved": m.resolved,
            }
            for m in mistake_rows
        ],
        "revision_items": [
            {
                "entity_type": r.entity_type,
                "entity_id": r.entity_id,
                "title": r.title,
                "track_slug": r.track_slug,
                "ease_factor": r.ease_factor,
                "interval_days": r.interval_days,
                "repetitions": r.repetitions,
                "priority_boost": r.priority_boost,
                "due_at": r.due_at.isoformat(),
            }
            for r in revision_rows
        ],
        "user_notes": [
            {
                "entity_type": n.entity_type,
                "entity_id": n.entity_id,
                "body": n.body,
            }
            for n in note_rows
        ],
    }


@router.post("/import")
def import_progress(payload: ImportBackupIn, db: Session = Depends(get_db)) -> dict[str, Any]:
    restored = {"topic_progress": 0, "checklist_items": 0, "career_items": 0, "settings": False}

    if payload.settings:
        setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
        if setting:
            allowed_keys = {
                "active_track",
                "daily_lesson_target",
                "daily_problem_target",
                "daily_minutes_target",
                "pyodide_timeout_ms",
                "ai_provider",
                "ai_model",
                "mentor_strictness",
                "preferred_target_company",
            }
            for k, v in payload.settings.items():
                if k in allowed_keys and v is not None:
                    setattr(setting, k, v)
            restored["settings"] = True

    for row in payload.topic_progress:
        slug = row.get("topic_slug")
        if not slug:
            continue
        topic = db.query(Topic).filter(Topic.slug == slug).first()
        if not topic:
            continue
        tp = db.query(TopicProgress).filter(TopicProgress.topic_id == topic.id).first()
        if tp is None:
            tp = TopicProgress(topic_id=topic.id)
            db.add(tp)
        # Never allow blind MASTERED import without recorded score evidence
        desired_status = row.get("status", MasteryStatus.NOT_STARTED)
        score = row.get("best_assessment_score")
        if desired_status == MasteryStatus.MASTERED and (score is None or score < 80):
            desired_status = MasteryStatus.PRACTICING
        if desired_status in MasteryStatus.ALL:
            tp.status = desired_status
        tp.completed_steps = list(row.get("completed_steps") or [])
        tp.best_assessment_score = score
        tp.independent_solves = int(row.get("independent_solves") or 0)
        tp.hints_used = int(row.get("hints_used") or 0)
        tp.failed_attempts = int(row.get("failed_attempts") or 0)
        tp.time_spent_seconds = int(row.get("time_spent_seconds") or 0)
        restored["topic_progress"] += 1

    for row in payload.checklist_items:
        item = db.query(ChecklistItem).filter(ChecklistItem.slug == row.get("slug")).first()
        if item is not None:
            item.checked = bool(row.get("checked", False))
            restored["checklist_items"] += 1

    for row in payload.career_items:
        item = db.query(CareerItem).filter(CareerItem.slug == row.get("slug")).first()
        if item is not None:
            status = row.get("status")
            if status in MasteryStatus.ALL:
                item.status = status
            if "notes" in row and row["notes"] is not None:
                item.notes = str(row["notes"])
            restored["career_items"] += 1

    db.commit()
    return {"status": "imported", "restored": restored}
