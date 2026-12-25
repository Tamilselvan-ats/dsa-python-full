import os
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

os.environ["DATABASE_URL"] = f"sqlite:///{(BACKEND_ROOT / 'test_academy_m5.db').as_posix()}"

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.routers.api import (  # noqa: E402
    analytics,
    create_manual_revision,
    create_mistake,
    create_problem_submission,
    delete_revision_item,
    get_revision_centre,
    review_revision_item,
    update_career_item,
    update_mistake,
)
from app.schemas import (  # noqa: E402
    CareerItemUpdateIn,
    ManualRevisionCreateIn,
    MistakeCreateIn,
    MistakeUpdateIn,
    SubmissionCreateIn,
)
from app.services.seeder import seed_database  # noqa: E402


def _fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    seed_database(db)
    return db


def test_manual_revision_sm2_and_delete():
    db = _fresh_db()
    try:
        item = create_manual_revision(
            ManualRevisionCreateIn(title="Review deepcopy", track_slug="python", due_in_days=0, priority_boost=2),
            db,
        )
        assert item.is_overdue is True
        assert item.entity_type == "manual"

        # Rate 'Good' (3) then 'Easy' (4) -> interval grows
        r1 = review_revision_item(item.id, rating=3, db=db)
        assert r1["interval_days"] >= 1
        r2 = review_revision_item(item.id, rating=4, db=db)
        assert r2["interval_days"] > r1["interval_days"]

        # Delete cleans up
        del_res = delete_revision_item(item.id, db)
        assert del_res["deleted"] is True
        assert len(get_revision_centre(db)["queue"]) == 0
    finally:
        db.close()


def test_mistake_create_and_resolve():
    db = _fresh_db()
    try:
        m = create_mistake(
            MistakeCreateIn(category="edge-case", description="Forgot empty array check", fix_note="Add `if not nums: return 0`"),
            db,
        )
        assert m.resolved is False
        resolved = update_mistake(m.id, MistakeUpdateIn(resolved=True), db)
        assert resolved.resolved is True
    finally:
        db.close()


def test_analytics_categories_difficulty_and_ratio():
    db = _fresh_db()
    try:
        create_problem_submission(
            "two-sum-hashmap",
            SubmissionCreateIn(code="def solve(): pass", passed_count=4, total_count=4, used_hint=False),
            db,
        )
        create_problem_submission(
            "maximum-subarray-kadane",
            SubmissionCreateIn(code="def solve(): pass", passed_count=3, total_count=3, used_hint=True, hints_count=2),
            db,
        )
        a = analytics(db)
        assert len(a["category_breakdown"]) >= 10
        easy_stat = next(d for d in a["difficulty_stats"] if d["difficulty"] == "easy")
        med_stat = next(d for d in a["difficulty_stats"] if d["difficulty"] == "medium")
        assert easy_stat["solved_problems"] == 1
        assert easy_stat["accuracy_percent"] == 100.0
        assert med_stat["solved_problems"] == 1
        assert a["submission_ratio"]["independent_accepted"] == 1
        assert a["submission_ratio"]["hinted_accepted"] == 1
    finally:
        db.close()


def test_career_notes_persist():
    db = _fresh_db()
    try:
        updated = update_career_item(
            "mock-dsa-coding",
            CareerItemUpdateIn(status="PRACTICING", notes="Paced 40m cleanly; clarify edge cases earlier."),
            db,
        )
        assert updated.status == "PRACTICING"
        assert "clarify edge cases" in updated.notes
    finally:
        db.close()


def teardown_module(_module):
    engine.dispose()
    db_file = BACKEND_ROOT / "test_academy_m5.db"
    if db_file.exists():
        db_file.unlink()
