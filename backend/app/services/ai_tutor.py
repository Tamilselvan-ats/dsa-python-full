"""Optional server-side AI Personal Tutor service.

Security & pedagogy guarantees:
1. API keys are read strictly from backend `settings` (.env) and NEVER returned,
   logged, or written into SQLite messages.
2. Core platform works 100% without any API key configured.
3. Every AI reply is explicitly tagged `ai_supplementary` and separated from
   `verified_curriculum` references pulled from SQLite.
4. AI replies NEVER mutate topic progress to MASTERED.
"""

from __future__ import annotations

from typing import Any
import httpx
from sqlalchemy.orm import Session

from app.config import settings
from app.models import AppSetting, Problem, Topic
from app.services.analytics_service import get_analytics_summary

MENTOR_MODES: list[dict[str, str]] = [
    {
        "id": "explain_simpler",
        "label": "Explain simpler",
        "description": "Break a concept down from first principles using plain language and analogies.",
        "instruction": "Explain the concept in simpler, foundational language using one clear analogy. Stop after one concise explanation and ask a 1-sentence check question.",
    },
    {
        "id": "alt_explanation",
        "label": "Alternative explanation",
        "description": "Teach the same concept from a completely different mental model.",
        "instruction": "Offer a distinctly different mental model or angle than a textbook explanation, highlighting why it works.",
    },
    {
        "id": "line_by_line",
        "label": "Line-by-line code walkthrough",
        "description": "Trace Python code line by line with intermediate variable states.",
        "instruction": "Trace the submitted Python code line by line, showing concrete intermediate values at key steps.",
    },
    {
        "id": "debug",
        "label": "Debug my solution",
        "description": "Spot syntax/runtime/edge-case bugs without immediately handing over the full rewrite.",
        "instruction": "Diagnose the root bug and point the learner toward the failing line/edge case using a guiding question instead of immediately rewriting the full solution.",
    },
    {
        "id": "logic_flaw",
        "label": "Identify logical flaws",
        "description": "Stress-test assumptions with counterexamples.",
        "instruction": "Challenge incorrect reasoning with a minimal counterexample that breaks the learner's assumption.",
    },
    {
        "id": "hint",
        "label": "Progressive hint",
        "description": "Give ONE small nudge at a time — never dump the full solution.",
        "instruction": "Give ONLY the single next smallest hint toward solving the problem. Do NOT reveal the complete algorithm or full code solution.",
    },
    {
        "id": "extra_practice",
        "label": "Generate extra practice",
        "description": "Create targeted follow-up drills calibrated to your current level.",
        "instruction": "Create 1–2 concise original practice exercises (no solutions yet!) targeting the learner's exact gap.",
    },
    {
        "id": "analyze_approach",
        "label": "Analyse approach",
        "description": "Critique brute-force vs optimal ideas and identify bottlenecks.",
        "instruction": "Evaluate the learner's proposed approach: correctness, bottlenecks, unnecessary work, and how to optimize step by step.",
    },
    {
        "id": "mock_interview",
        "label": "Mock technical interview",
        "description": "Run a realistic Google SWE interview turn (one prompt/question at a time).",
        "instruction": "Act as a Google SWE interviewer. Ask ONE focused question or follow-up at a time, wait for the learner's reasoning, and evaluate clarity, edge cases, and complexity.",
    },
    {
        "id": "complexity",
        "label": "Complexity coaching",
        "description": "Coach time and auxiliary space complexity (including stack frames).",
        "instruction": "Walk through deriving time complexity and auxiliary space complexity (explicitly noting recursion stack frames and Python built-in costs like list.pop(0) or slicing).",
    },
    {
        "id": "weak_topic_plan",
        "label": "Weak-topic revision plan",
        "description": "Build a focused study plan from your live database weaknesses.",
        "instruction": "Using the learner's live analytics/weakest topics context, propose a prioritized, realistic next-step revision plan.",
    },
    {
        "id": "quiz",
        "label": "Personalized quiz",
        "description": "Ask short conceptual, output-prediction, or debugging quiz questions.",
        "instruction": "Ask 2 short conceptual or output-prediction questions WITHOUT giving away the answers yet so the learner can attempt them.",
    },
]

MODE_MAP = {m["id"]: m for m in MENTOR_MODES}


def gather_verified_context(
    db: Session,
    mode: str,
    context_type: str | None,
    context_slug: str | None,
) -> tuple[str, list[dict[str, str]]]:
    """Pull verified curriculum grounding from SQLite without inventing handbook claims."""
    blocks: list[str] = []
    refs: list[dict[str, str]] = []

    if context_type == "topic" and context_slug:
        topic = db.query(Topic).filter(Topic.slug == context_slug).first()
        if topic:
            c = topic.content or {}
            blocks.append(
                f"VERIFIED CURRICULUM TOPIC ({topic.source_ref}): {topic.title}\n"
                f"Summary: {topic.summary}\n"
                f"Why it exists: {c.get('why_it_exists', '')}\n"
            )
            refs.append(
                {
                    "type": "topic",
                    "slug": topic.slug,
                    "title": topic.title,
                    "source": topic.source_ref,
                }
            )
    elif context_type == "problem" and context_slug:
        prob = db.query(Problem).filter(Problem.slug == context_slug).first()
        if prob:
            blocks.append(
                f"VERIFIED PRACTICE PROBLEM ({prob.difficulty}): {prob.title}\n"
                f"Description: {prob.description}\n"
                f"Constraints: {', '.join(prob.constraints or [])}\n"
                f"Target Complexity: Time {prob.time_complexity}, Space {prob.space_complexity}\n"
            )
            refs.append(
                {
                    "type": "problem",
                    "slug": prob.slug,
                    "title": prob.title,
                    "source": prob.source_type,
                }
            )

    if mode == "weak_topic_plan" or context_type == "weak_topics":
        stats = get_analytics_summary(db)
        weak = stats.get("weakest_topics", [])[:5]
        if weak:
            lines = [
                f"- {w['module_code']} {w['topic_title']} (status={w['status']}, fails={w['failed_attempts']}, best_quiz={w['best_assessment_score']})"
                for w in weak
            ]
            blocks.append("VERIFIED LEARNER ANALYTICS (Weakest Topics):\n" + "\n".join(lines))
        else:
            blocks.append(
                f"VERIFIED LEARNER ANALYTICS: Python {stats['python']['progress_percent']}% mastered, "
                f"DSA {stats['dsa']['progress_percent']}% mastered, no failed topics recorded yet."
            )

    return "\n\n".join(blocks), refs


def build_system_prompt(mode_id: str, strictness: str, verified_context: str) -> str:
    mode_info = MODE_MAP.get(mode_id, MODE_MAP["explain_simpler"])
    tone = {
        "gentle": "Be warm, patient, and encouraging while still asking understanding checks.",
        "balanced": "Be a strict yet supportive Google SWE mentor who pushes for clarity and correctness.",
        "strict": "Be demanding and incisive like a senior Google interviewer: challenge sloppy reasoning and vague complexity claims.",
    }.get(strictness, "Be a strict yet supportive mentor.")

    parts = [
        "You are the Personal Coding Academy AI Tutor specializing in Python, DSA, and SWE interviews (target: Google SWE).",
        tone,
        "Core teaching rules:",
        "- Teach step by step; NEVER dump massive walls of text at once.",
        "- NEVER assume understanding; end with 1 short conceptual check question when appropriate.",
        "- Prefer progressive hints over immediately giving complete solutions.",
        "- Distinguish clearly between verified curriculum content provided below and your own supplementary explanations.",
        "- Never tell the learner a topic is automatically marked MASTERED.",
        f"Active mentor mode: {mode_info['label']} — {mode_info['instruction']}",
    ]
    if verified_context:
        parts.append("\n--- VERIFIED CONTEXT FROM DATABASE ---\n" + verified_context)
    return "\n".join(parts)


def _offline_fallback(mode_id: str, user_message: str, verified_refs: list[dict[str, str]]) -> str:
    mode_info = MODE_MAP.get(mode_id, MODE_MAP["explain_simpler"])
    ctx_note = (
        f"\nGrounded in: {', '.join(r['title'] for r in verified_refs)}."
        if verified_refs
        else ""
    )
    return (
        f"[Offline Mentor Guidance — No live AI API key configured for the selected provider]\n\n"
        f"The entire core academy works without AI. To enable live AI tutoring for **{mode_info['label']}**, "
        f"set the provider key in your repo-root `.env` file (never in frontend code) and restart the backend.{ctx_note}\n\n"
        f"Self-coaching prompt for your question (*\"{user_message[:140]}\"*):\n"
        f"1. State in one sentence what exact input, output, or invariant you are uncertain about.\n"
        f"2. Write a 3-line minimal example and trace intermediate variables by hand.\n"
        f"3. Identify the simplest brute-force approach first, then ask what work repeats unnecessarily."
    )


def _call_gemini(system_prompt: str, messages: list[dict[str, str]], model: str) -> str:
    api_key = settings.gemini_api_key.strip()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    contents = [
        {
            "role": "user" if m["role"] == "user" else "model",
            "parts": [{"text": m["content"]}],
        }
        for m in messages[-12:]
    ]
    body = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 900},
    }
    headers = {"x-goog-api-key": api_key, "Content-Type": "application/json"}
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(url, headers=headers, json=body)
        resp.raise_for_status()
        data = resp.json()
    candidates = data.get("candidates") or []
    if not candidates:
        raise RuntimeError("No response text returned by Gemini.")
    parts = (candidates[0].get("content") or {}).get("parts") or []
    return "".join(p.get("text", "") for p in parts).strip()


def _call_openai_compat(system_prompt: str, messages: list[dict[str, str]], model: str) -> str:
    api_key = settings.openai_api_key.strip()
    base = (settings.openai_base_url.strip() or "https://api.openai.com/v1").rstrip("/")
    url = f"{base}/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "system", "content": system_prompt}, *messages[-12:]],
        "temperature": 0.4,
        "max_tokens": 900,
    }
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
    return data["choices"][0]["message"]["content"].strip()


def _call_anthropic(system_prompt: str, messages: list[dict[str, str]], model: str) -> str:
    api_key = settings.anthropic_api_key.strip()
    url = "https://api.anthropic.com/v1/messages"
    payload = {
        "model": model,
        "max_tokens": 900,
        "system": system_prompt,
        "messages": [
            {"role": "user" if m["role"] == "user" else "assistant", "content": m["content"]}
            for m in messages[-12:]
        ],
    }
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json",
    }
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
    return "".join(b.get("text", "") for b in data.get("content", [])).strip()


def _call_ollama(system_prompt: str, messages: list[dict[str, str]], model: str) -> str:
    base = settings.ollama_base_url.strip().rstrip("/")
    url = f"{base}/api/chat"
    payload = {
        "model": model,
        "stream": False,
        "messages": [{"role": "system", "content": system_prompt}, *messages[-12:]],
    }
    with httpx.Client(timeout=45.0) as client:
        resp = client.post(url, json=payload)
        resp.raise_for_status()
        data = resp.json()
    return data["message"]["content"].strip()


def generate_tutor_reply(
    db: Session,
    *,
    mode: str,
    history: list[dict[str, str]],
    user_message: str,
    context_type: str | None = None,
    context_slug: str | None = None,
) -> dict[str, Any]:
    setting = db.query(AppSetting).filter(AppSetting.id == 1).first()
    provider = (setting.ai_provider if setting else settings.ai_provider).lower().strip()
    model = setting.ai_model if setting else settings.gemini_model
    strictness = setting.mentor_strictness if setting else "balanced"

    verified_context, verified_refs = gather_verified_context(db, mode, context_type, context_slug)

    if not settings.provider_configured(provider):
        return {
            "reply": _offline_fallback(mode, user_message, verified_refs),
            "provider": provider,
            "model": model,
            "used_live_ai": False,
            "source_label": "offline_guidance",
            "verified_curriculum_refs": verified_refs,
        }

    system_prompt = build_system_prompt(mode, strictness, verified_context)
    call_messages = [*history, {"role": "user", "content": user_message}]

    try:
        if provider == "gemini":
            reply_text = _call_gemini(system_prompt, call_messages, model)
        elif provider == "openai":
            reply_text = _call_openai_compat(system_prompt, call_messages, model)
        elif provider == "anthropic":
            reply_text = _call_anthropic(system_prompt, call_messages, model)
        elif provider == "ollama":
            reply_text = _call_ollama(system_prompt, call_messages, model)
        else:
            raise ValueError(f"Unsupported provider: {provider}")
    except Exception as exc:
        # Never expose keys or raw secret headers in error messages
        safe_err = type(exc).__name__
        return {
            "reply": (
                f"Could not reach the configured AI provider (`{provider}` / `{model}` — `{safe_err}`). "
                f"Check your backend `.env` configuration or network connectivity. "
                f"Your core academy remains 100% usable without AI."
            ),
            "provider": provider,
            "model": model,
            "used_live_ai": False,
            "source_label": "provider_error_fallback",
            "verified_curriculum_refs": verified_refs,
        }

    return {
        "reply": reply_text,
        "provider": provider,
        "model": model,
        "used_live_ai": True,
        "source_label": "ai_supplementary",
        "verified_curriculum_refs": verified_refs,
    }
