import os
import sys
from pathlib import Path
from unittest.mock import patch

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

os.environ["DATABASE_URL"] = f"sqlite:///{(BACKEND_ROOT / 'test_academy_m6.db').as_posix()}"

from app.config import settings  # noqa: E402
from app.database import Base, SessionLocal, engine  # noqa: E402
from app.routers.api import (  # noqa: E402
    dashboard,
    delete_tutor_conversation,
    get_tutor_conversation,
    list_tutor_conversations,
    tutor_chat,
    tutor_modes,
)
from app.schemas import TutorChatIn  # noqa: E402
from app.services.seeder import seed_database  # noqa: E402


def _fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    seed_database(db)
    return db


def test_all_12_mentor_modes_available():
    modes = tutor_modes()
    assert len(modes) == 12
    ids = {m["id"] for m in modes}
    for required in ("explain_simpler", "line_by_line", "debug", "hint", "mock_interview", "weak_topic_plan", "quiz"):
        assert required in ids


def test_graceful_offline_fallback_without_key():
    db = _fresh_db()
    try:
        with patch.object(settings, "gemini_api_key", ""):
            res = tutor_chat(
                TutorChatIn(
                    mode="hint",
                    message="How do I solve Pair Sum in O(n)?",
                    context_type="problem",
                    context_slug="two-sum-hashmap",
                ),
                db,
            )
            latest = res["latest"]
            assert latest["used_live_ai"] is False
            assert latest["source_label"] == "offline_guidance"
            assert len(latest["verified_curriculum_refs"]) == 1
            assert latest["verified_curriculum_refs"][0]["slug"] == "two-sum-hashmap"
    finally:
        db.close()


def test_mocked_live_reply_labels_source_never_masters_and_never_leaks_key():
    db = _fresh_db()
    try:
        fake_secret = "AIzaFAKE_SECRET_KEY_123456"
        with patch.object(settings, "gemini_api_key", fake_secret), patch(
            "app.services.ai_tutor._call_gemini",
            return_value="Hint: think about what complement value completes `target`. What should you check before storing?",
        ):
            res = tutor_chat(
                TutorChatIn(
                    mode="hint",
                    message="Stuck on Two Sum",
                    context_type="topic",
                    context_slug="py-ch16-mutability-hashing-t03",
                ),
                db,
            )
            assert fake_secret not in str(res)
            assert res["latest"]["used_live_ai"] is True
            assert res["latest"]["source_label"] == "ai_supplementary"
            assert res["latest"]["verified_curriculum_refs"][0]["source"] == "handbook"

            # Never marks any topic MASTERED
            assert dashboard(db)["python_progress"]["mastered_count"] == 0

            # Conversation history CRUD
            convs = list_tutor_conversations(db)
            assert len(convs) == 1
            detail = get_tutor_conversation(convs[0]["id"], db)
            assert len(detail["messages"]) == 2
            assert delete_tutor_conversation(convs[0]["id"], db)["deleted"] is True
            assert list_tutor_conversations(db) == []
    finally:
        db.close()


def teardown_module(_module):
    engine.dispose()
    db_file = BACKEND_ROOT / "test_academy_m6.db"
    if db_file.exists():
        db_file.unlink()
