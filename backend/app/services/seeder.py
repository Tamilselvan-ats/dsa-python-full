from sqlalchemy.orm import Session

from app.content.dsa.registry import ALL_DSA_MODULE_CONTENT, DSA_PROBLEMS
from app.content.python.registry import (
    ALL_PYTHON_CHAPTER_CONTENT,
    MINI_PROJECT_CONTENT,
)
from app.content.seed_data import (
    CAREER_ITEMS,
    CHECKLIST_ITEMS,
    DSA_MODULES,
    MINI_PROJECTS,
    PYTHON_CHAPTERS,
    TRACKS,
)
from app.models import (
    AppSetting,
    CareerItem,
    ChecklistItem,
    MiniProject,
    Module,
    Problem,
    Topic,
    Track,
)


def seed_database(db: Session) -> None:
    """Idempotently populate canonical curriculum structure and default settings.

    Never overwrites existing learner progress, notes, or user-configured settings.
    """
    # 1. Default settings row (id=1)
    if db.query(AppSetting).filter(AppSetting.id == 1).first() is None:
        db.add(AppSetting(id=1))
        db.flush()

    # 2. Tracks
    track_map: dict[str, Track] = {}
    for data in TRACKS:
        track = db.query(Track).filter(Track.slug == data["slug"]).first()
        if track is None:
            track = Track(**data)
            db.add(track)
            db.flush()
        else:
            track.title = data["title"]
            track.subtitle = data["subtitle"]
            track.description = data["description"]
            track.order_index = data["order_index"]
        track_map[track.slug] = track

    # 3. Python Chapters (1-19) — canonical handbook skeleton
    py_track = track_map["python"]
    for ch in PYTHON_CHAPTERS:
        module = db.query(Module).filter(Module.slug == ch["slug"]).first()
        if module is None:
            module = Module(
                track_id=py_track.id,
                slug=ch["slug"],
                order_index=ch["order_index"],
                code=ch["code"],
                title=ch["title"],
                summary=ch["summary"],
                category=ch["category"],
                level=ch["level"],
                source_ref="handbook",
                content_ready=False,
                planned_topics=ch["planned_topics"],
            )
            db.add(module)
            db.flush()
        else:
            module.title = ch["title"]
            module.summary = ch["summary"]
            module.planned_topics = ch["planned_topics"]

        # Populate rich canonical Python handbook content (Milestone 2)
        chapter_units = ALL_PYTHON_CHAPTER_CONTENT.get(ch["slug"], [])
        module.content_ready = bool(chapter_units)

        for idx, topic_title in enumerate(ch["planned_topics"], start=1):
            topic_slug = f"{ch['slug']}-t{idx:02d}"
            unit_data = chapter_units[idx - 1] if idx - 1 < len(chapter_units) else None
            existing_topic = db.query(Topic).filter(Topic.slug == topic_slug).first()
            if existing_topic is None:
                db.add(
                    Topic(
                        module_id=module.id,
                        slug=topic_slug,
                        order_index=idx,
                        title=unit_data["title"] if unit_data else topic_title,
                        summary=unit_data["summary"] if unit_data else f"Canonical handbook unit under {ch['code']}: {ch['title']}.",
                        source_ref="handbook",
                        content_ready=bool(unit_data),
                        requires_coding_evidence=unit_data.get("requires_coding_evidence", True) if unit_data else True,
                        estimated_minutes=unit_data.get("estimated_minutes", 20) if unit_data else 20,
                        content=unit_data["content"] if unit_data else {},
                    )
                )
            elif unit_data:
                existing_topic.title = unit_data["title"]
                existing_topic.summary = unit_data["summary"]
                existing_topic.content_ready = True
                existing_topic.requires_coding_evidence = unit_data.get("requires_coding_evidence", True)
                existing_topic.estimated_minutes = unit_data.get("estimated_minutes", 20)
                existing_topic.content = unit_data["content"]

    # 4. DSA Modules (1-15 + Bonus 16)
    dsa_track = track_map["dsa"]
    for slug, code, order_idx, title, category, level, summary, planned_topics in DSA_MODULES:
        module = db.query(Module).filter(Module.slug == slug).first()
        if module is None:
            module = Module(
                track_id=dsa_track.id,
                slug=slug,
                order_index=order_idx,
                code=code,
                title=title,
                summary=summary,
                category=category,
                level=level,
                source_ref="academy",
                content_ready=False,
                planned_topics=planned_topics,
            )
            db.add(module)
            db.flush()
        else:
            module.title = title
            module.summary = summary
            module.planned_topics = planned_topics

        # Populate rich DSA Academy content (Milestone 3)
        dsa_units = ALL_DSA_MODULE_CONTENT.get(slug, [])
        module.content_ready = bool(dsa_units)

        for idx, topic_title in enumerate(planned_topics, start=1):
            topic_slug = f"{slug}-t{idx:02d}"
            unit_data = dsa_units[idx - 1] if idx - 1 < len(dsa_units) else None
            existing_topic = db.query(Topic).filter(Topic.slug == topic_slug).first()
            if existing_topic is None:
                db.add(
                    Topic(
                        module_id=module.id,
                        slug=topic_slug,
                        order_index=idx,
                        title=unit_data["title"] if unit_data else topic_title,
                        summary=unit_data["summary"] if unit_data else f"DSA Academy unit under {code}: {title}.",
                        source_ref="academy",
                        content_ready=bool(unit_data),
                        requires_coding_evidence=unit_data.get("requires_coding_evidence", True) if unit_data else True,
                        estimated_minutes=unit_data.get("estimated_minutes", 25) if unit_data else 25,
                        content=unit_data["content"] if unit_data else {},
                    )
                )
            elif unit_data:
                existing_topic.title = unit_data["title"]
                existing_topic.summary = unit_data["summary"]
                existing_topic.content_ready = True
                existing_topic.requires_coding_evidence = unit_data.get("requires_coding_evidence", True)
                existing_topic.estimated_minutes = unit_data.get("estimated_minutes", 25)
                existing_topic.content = unit_data["content"]

    # 5. Handbook Mini-projects (all 6)
    for slug, order_idx, title, summary, concepts, requirements in MINI_PROJECTS:
        extra = MINI_PROJECT_CONTENT.get(slug, {})
        starter = extra.get("starter_code", f"# Mini-project {order_idx}: {title}\n")
        mp = db.query(MiniProject).filter(MiniProject.slug == slug).first()
        if mp is None:
            db.add(
                MiniProject(
                    slug=slug,
                    order_index=order_idx,
                    title=title,
                    summary=summary,
                    concepts_used=concepts,
                    requirements=requirements,
                    starter_code=starter,
                    content_ready=bool(extra),
                )
            )
        elif extra:
            mp.starter_code = starter
            mp.content_ready = True

    # 6. Chapter 19 Mastery Checklist
    for slug, group_name, order_idx, label, linked_module_slug in CHECKLIST_ITEMS:
        if db.query(ChecklistItem).filter(ChecklistItem.slug == slug).first() is None:
            db.add(
                ChecklistItem(
                    slug=slug,
                    group_name=group_name,
                    order_index=order_idx,
                    label=label,
                    linked_module_slug=linked_module_slug,
                    checked=False,
                    verified_by_evidence=False,
                )
            )

    # 7. Career Preparation tracks & mock interview rounds
    for slug, item_type, order_idx, title, summary, subtopics in CAREER_ITEMS:
        if db.query(CareerItem).filter(CareerItem.slug == slug).first() is None:
            db.add(
                CareerItem(
                    slug=slug,
                    item_type=item_type,
                    order_index=order_idx,
                    title=title,
                    summary=summary,
                    subtopics=subtopics,
                )
            )

    # 8. Curated DSA Problem Library
    for pdata in DSA_PROBLEMS:
        existing_p = db.query(Problem).filter(Problem.slug == pdata["slug"]).first()
        if existing_p is None:
            db.add(Problem(**pdata))
        else:
            for k, v in pdata.items():
                if k != "slug":
                    setattr(existing_p, k, v)

    db.commit()
