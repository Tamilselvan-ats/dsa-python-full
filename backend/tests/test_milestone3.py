import os
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

os.environ["DATABASE_URL"] = f"sqlite:///{(BACKEND_ROOT / 'test_academy_m3.db').as_posix()}"

from app.content.dsa.registry import ALL_DSA_MODULE_CONTENT, DSA_PROBLEMS  # noqa: E402
from app.database import Base, SessionLocal, engine  # noqa: E402
from app.routers.api import (  # noqa: E402
    get_problem,
    get_problem_note,
    get_problem_solutions,
    get_topic,
    list_problems,
    list_track_modules,
    save_problem_note,
)
from app.services.seeder import seed_database  # noqa: E402


def _fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    seed_database(db)
    return db


def test_all_16_dsa_modules_populated():
    db = _fresh_db()
    try:
        mods = list_track_modules("dsa", db)
        assert len(mods) == 16
        total_topics = 0
        for m in mods:
            assert m.content_ready is True, f"{m.slug} missing content_ready"
            assert m.topic_count == len(ALL_DSA_MODULE_CONTENT[m.slug]), (
                f"{m.slug} count mismatch: db={m.topic_count} vs content={len(ALL_DSA_MODULE_CONTENT[m.slug])}"
            )
            total_topics += m.topic_count
        assert total_topics >= 80

        # Confirm interactive dry-run steps exist
        sample = get_topic("dsa-m02-arrays-strings-t03", db)
        assert len(sample.content.get("dry_run_steps", [])) >= 2
        assert sample.content.get("comparison") is not None
    finally:
        db.close()


def test_every_problem_optimal_solution_passes_all_test_cases():
    """Verify no untested or buggy reference solutions are shipped."""
    for p in DSA_PROBLEMS:
        code = p["optimal_solution"]["code"]
        ns: dict = {}
        exec(compile(code, f"<problem:{p['slug']}>", "exec"), ns)
        assert "solve" in ns, f"{p['slug']} missing solve()"
        for idx, tc in enumerate(p["test_cases"]):
            actual = ns["solve"](**tc["input"])
            assert actual == tc["expected"], (
                f"{p['slug']} test #{idx} failed: got {actual!r}, expected {tc['expected']!r}"
            )


def test_problem_api_hides_hidden_tests_and_persists_notes():
    db = _fresh_db()
    try:
        all_p = list_problems(difficulty=None, tag=None, db=db)
        assert len(all_p) == len(DSA_PROBLEMS)

        detail = get_problem("two-sum-hashmap", db)
        assert all(not tc.get("hidden", False) for tc in detail.test_cases)
        assert len(detail.hints) == 3

        sol = get_problem_solutions("two-sum-hashmap", db)
        assert "def solve" in sol["optimal_solution"]["code"]

        save_problem_note("two-sum-hashmap", {"body": "Use hash map after checking complement."}, db)
        note = get_problem_note("two-sum-hashmap", db)
        assert "complement" in note["body"]
    finally:
        db.close()


def teardown_module(_module):
    engine.dispose()
    db_file = BACKEND_ROOT / "test_academy_m3.db"
    if db_file.exists():
        db_file.unlink()
