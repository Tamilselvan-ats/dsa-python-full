import os
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

os.environ["DATABASE_URL"] = f"sqlite:///{(BACKEND_ROOT / 'test_academy_m2.db').as_posix()}"

from app.content.python.registry import ALL_PYTHON_CHAPTER_CONTENT  # noqa: E402
from app.database import Base, SessionLocal, engine  # noqa: E402
from app.routers.api import (  # noqa: E402
    assess_topic,
    get_python_appendix,
    get_revision_centre,
    get_topic,
    list_mini_projects,
    list_track_modules,
    update_mini_project,
    update_topic_progress,
)
from app.schemas import (  # noqa: E402
    MiniProjectUpdateIn,
    TopicAssessIn,
    TopicProgressUpdateIn,
)
from app.services.seeder import seed_database  # noqa: E402


def _fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    seed_database(db)
    return db


def test_all_19_python_chapters_fully_populated():
    db = _fresh_db()
    try:
        mods = list_track_modules("python", db)
        assert len(mods) == 19
        total_topics = 0
        for m in mods:
            assert m.content_ready is True, f"{m.slug} missing content_ready"
            assert m.topic_count == len(ALL_PYTHON_CHAPTER_CONTENT[m.slug]), (
                f"{m.slug} topic count mismatch: db={m.topic_count}, content={len(ALL_PYTHON_CHAPTER_CONTENT[m.slug])}"
            )
            total_topics += m.topic_count
        assert total_topics >= 100

        # Ensure every Ch 15 stdlib unit is present
        ch15_units = ALL_PYTHON_CHAPTER_CONTENT["py-ch15-stdlib-toolkit"]
        ch15_titles = " ".join(u["title"].lower() for u in ch15_units)
        for keyword in [
            "collections",
            "counter",
            "defaultdict",
            "deque",
            "chainmap",
            "namedtuple",
            "heapq",
            "bisect",
            "itertools",
            "functools",
            "math",
            "sys",
            "string",
            "copy",
            "typing",
            "json",
            "built-ins",
        ]:
            assert keyword in ch15_titles, f"Missing stdlib keyword: {keyword}"
    finally:
        db.close()


def test_topic_answers_are_stripped_from_get():
    db = _fresh_db()
    try:
        detail = get_topic("py-ch01-mental-model-t01", db)
        items = detail.content.get("assessment_items", [])
        assert len(items) >= 3
        for item in items:
            assert "answer_index" not in item
            assert "explanation" not in item
    finally:
        db.close()


def test_assessment_grading_mistake_logging_and_mastery_unlock():
    db = _fresh_db()
    try:
        slug = "py-ch01-mental-model-t01"
        raw_questions = ALL_PYTHON_CHAPTER_CONTENT["py-ch01-mental-model"][0]["content"]["assessment_items"]

        # 1. Fail assessment -> NEEDS_REVISION + mistake logged + revision scheduled
        wrong_answers = {q["id"]: (q["answer_index"] + 1) % len(q["options"]) for q in raw_questions}
        fail_res = assess_topic(slug, TopicAssessIn(answers=wrong_answers, time_spent_seconds=90), db)
        assert fail_res["passed"] is False
        assert fail_res["mastery_granted"] is False
        assert fail_res["progress"]["status"] == "NEEDS_REVISION"

        rev = get_revision_centre(db)
        assert len(rev["mistakes"]) == len(raw_questions)
        assert len(rev["queue"]) >= 1

        # 2. Pass assessment WITHOUT independent solve -> mastery still blocked
        right_answers = {q["id"]: q["answer_index"] for q in raw_questions}
        pass_no_code = assess_topic(slug, TopicAssessIn(answers=right_answers, time_spent_seconds=90), db)
        assert pass_no_code["passed"] is True
        assert pass_no_code["score_percent"] == 100.0
        assert pass_no_code["mastery_granted"] is False
        assert len(pass_no_code["mastery_blockers"]) >= 1

        # 3. Record 1 independent solve -> Request mastery -> MASTERED granted!
        update_topic_progress(
            slug,
            TopicProgressUpdateIn(completed_step="independent", independent_solve_delta=1),
            db,
        )
        granted = update_topic_progress(
            slug,
            TopicProgressUpdateIn(completed_step="completion", request_mastery=True),
            db,
        )
        assert granted["mastery_granted"] is True
        assert granted["progress"]["status"] == "MASTERED"
    finally:
        db.close()


def test_mini_projects_and_appendix():
    db = _fresh_db()
    try:
        projects = list_mini_projects(db)
        assert len(projects) == 6
        for mp in projects:
            assert mp.content_ready is True
            assert len(mp.starter_code) > 40
            assert len(mp.reference_solution) > 40

        updated = update_mini_project(
            "mp-student-marks-manager",
            MiniProjectUpdateIn(submitted_code="print('my draft')", status="IN_PROGRESS"),
            db,
        )
        assert updated.submitted_code == "print('my draft')"
        assert updated.status == "IN_PROGRESS"

        appendix = get_python_appendix()
        assert len(appendix["module_index"]) == 8
        assert len(appendix["official_links"]) == 14
    finally:
        db.close()


def teardown_module(_module):
    engine.dispose()
    db_file = BACKEND_ROOT / "test_academy_m2.db"
    if db_file.exists():
        db_file.unlink()
