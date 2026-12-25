import os
import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

# Use an isolated temporary SQLite DB for tests
os.environ["DATABASE_URL"] = f"sqlite:///{(BACKEND_ROOT / 'test_academy.db').as_posix()}"

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.routers.api import (  # noqa: E402
    dashboard,
    export_progress,
    get_settings,
    health_check,
    import_progress,
    list_career_items,
    list_checklist,
    list_mini_projects,
    list_track_modules,
    toggle_checklist_item,
    tutor_status,
    update_settings,
    update_topic_progress,
)
from app.schemas import (  # noqa: E402
    ChecklistToggleIn,
    ImportBackupIn,
    SettingsUpdateIn,
    TopicProgressUpdateIn,
)
from app.services.seeder import seed_database  # noqa: E402


def _fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    seed_database(db)
    return db


def test_health_and_idempotent_seed():
    db = _fresh_db()
    try:
        assert health_check(db)["tracks_loaded"] == 3
        # Re-seed must be strictly idempotent
        seed_database(db)
        assert len(list_track_modules("python", db)) == 19
        assert len(list_track_modules("dsa", db)) == 16
        assert len(list_mini_projects(db)) == 6
        assert len(list_checklist(db)) == 33
        assert len(list_career_items(db)) == 14
    finally:
        db.close()


def test_dashboard_has_zero_fake_stats():
    db = _fresh_db()
    try:
        data = dashboard(db)
        assert data["python_progress"]["progress_percent"] == 0.0
        assert data["python_progress"]["mastered_count"] == 0
        assert data["dsa_progress"]["progress_percent"] == 0.0
        assert data["streak_days"] == 0
        assert data["recent_activity"] == []
        assert data["upcoming_revisions"] == []
        assert data["recommended_next_lesson"] is not None
    finally:
        db.close()


def test_mastery_gating_blocks_unverified_mastery():
    db = _fresh_db()
    try:
        res = update_topic_progress(
            "py-ch01-mental-model-t01",
            TopicProgressUpdateIn(
                completed_step="concept",
                request_mastery=True,
                time_spent_seconds=120,
            ),
            db,
        )
        assert res["mastery_granted"] is False
        assert res["progress"]["status"] != "MASTERED"
        assert len(res["mastery_blockers"]) >= 1
    finally:
        db.close()


def test_settings_update_and_no_secret_leak():
    db = _fresh_db()
    try:
        updated = update_settings(
            SettingsUpdateIn(
                daily_problem_target=4,
                active_track="dsa",
                mentor_strictness="strict",
            ),
            db,
        )
        assert updated.daily_problem_target == 4
        assert updated.active_track == "dsa"

        status = tutor_status(db)
        assert "AIza" not in str(status)
        assert status["key_storage"] == "server_env_only"
        assert status["core_platform_works_without_ai"] is True
    finally:
        db.close()


def test_export_and_import_roundtrip():
    db = _fresh_db()
    try:
        toggle_checklist_item("chk-found-1", ChecklistToggleIn(checked=True), db)
        update_settings(SettingsUpdateIn(daily_minutes_target=90), db)
        exported = export_progress(db)
        assert "AIza" not in str(exported)

        toggle_checklist_item("chk-found-1", ChecklistToggleIn(checked=False), db)
        update_settings(SettingsUpdateIn(daily_minutes_target=30), db)

        imp = import_progress(ImportBackupIn(**exported), db)
        assert imp["status"] == "imported"
        assert imp["restored"]["settings"] is True

        assert get_settings(db).daily_minutes_target == 90
        chk1 = next(c for c in list_checklist(db) if c.slug == "chk-found-1")
        assert chk1.checked is True
    finally:
        db.close()


def test_import_blocks_unverified_mastered_status():
    db = _fresh_db()
    try:
        imp = import_progress(
            ImportBackupIn(
                topic_progress=[
                    {
                        "topic_slug": "py-ch01-mental-model-t01",
                        "status": "MASTERED",
                        "best_assessment_score": 40,
                    }
                ]
            ),
            db,
        )
        assert imp["restored"]["topic_progress"] == 1
        data = dashboard(db)
        assert data["python_progress"]["mastered_count"] == 0
    finally:
        db.close()


def teardown_module(_module):
    engine.dispose()
    db_file = BACKEND_ROOT / "test_academy.db"
    if db_file.exists():
        db_file.unlink()
