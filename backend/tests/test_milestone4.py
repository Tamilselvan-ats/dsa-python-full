import os
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

os.environ["DATABASE_URL"] = f"sqlite:///{(BACKEND_ROOT / 'test_academy_m4.db').as_posix()}"

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.routers.api import (  # noqa: E402
    create_problem_submission,
    dashboard,
    get_problem_test_bundle,
    get_revision_centre,
    list_problem_submissions,
)
from app.schemas import SubmissionCreateIn  # noqa: E402
from app.services.seeder import seed_database  # noqa: E402


def _fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    seed_database(db)
    return db


def test_test_bundle_includes_hidden_tests():
    db = _fresh_db()
    try:
        bundle = get_problem_test_bundle("two-sum-hashmap", db)
        assert any(tc.get("hidden", False) for tc in bundle["test_cases"])
    finally:
        db.close()


def test_failed_and_accepted_submissions_update_progress():
    db = _fresh_db()
    try:
        # 1. Failed submission logs mistake, revision item & failed attempt
        fail = create_problem_submission(
            "two-sum-hashmap",
            SubmissionCreateIn(
                code="def solve(nums, target): return []",
                passed_count=1,
                total_count=4,
                failed_case_summary="Case #2: expected [1, 2], got []",
                execution_ms=12.4,
                used_hint=False,
                hints_count=0,
            ),
            db,
        )
        assert fail.is_accepted is False

        rev = get_revision_centre(db)
        assert len(rev["mistakes"]) == 1
        assert len(rev["queue"]) == 1
        assert rev["queue"][0]["priority_boost"] >= 2

        # 2. Accepted independent submission updates solved count & streak (never auto-masters!)
        ok = create_problem_submission(
            "two-sum-hashmap",
            SubmissionCreateIn(
                code="def solve(nums, target): ...",
                passed_count=4,
                total_count=4,
                execution_ms=8.1,
                used_hint=False,
                hints_count=0,
                submitted_time_complexity="O(n)",
                submitted_space_complexity="O(n)",
            ),
            db,
        )
        assert ok.is_accepted is True
        assert ok.submitted_time_complexity == "O(n)"

        subs = list_problem_submissions("two-sum-hashmap", db)
        assert len(subs) == 2

        dash = dashboard(db)
        assert dash["problems"]["solved"] == 1
        assert dash["daily_target"]["problems_solved_today"] == 1
        assert dash["streak_days"] >= 1
        assert dash["dsa_progress"]["mastered_count"] == 0  # never auto-mastered!
    finally:
        db.close()


def teardown_module(_module):
    engine.dispose()
    db_file = BACKEND_ROOT / "test_academy_m4.db"
    if db_file.exists():
        db_file.unlink()
