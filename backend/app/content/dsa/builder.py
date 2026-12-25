"""Helper constructor for intuition-first DSA Academy lessons."""

from __future__ import annotations


def dsa_unit(
    title: str,
    summary: str,
    intuition: str,
    why_it_works: str = "",
    concept_paragraphs: list[str] | None = None,
    dry_run_steps: list[dict] | None = None,
    brute_force: dict | None = None,
    optimal: dict | None = None,
    key_insight: str = "",
    edge_cases: list[str] | None = None,
    time_complexity: str = "",
    space_complexity: str = "",
    tables: list[dict] | None = None,
    guided_exercises: list[dict] | None = None,
    independent_exercises: list[dict] | None = None,
    assessment_items: list[dict] | None = None,
    linked_problem_slugs: list[str] | None = None,
    estimated_minutes: int = 25,
    requires_coding_evidence: bool = True,
) -> dict:
    comparison = None
    if brute_force and optimal:
        comparison = {
            "brute_force": brute_force,
            "optimal": optimal,
            "key_insight": key_insight,
        }
    demos = []
    if optimal:
        demos.append(
            {
                "title": f"Python implementation — {title}",
                "code": optimal["code"],
                "expected_output": optimal.get("expected_output", "See dry-run trace above."),
                "line_by_line": optimal.get("line_by_line", []),
            }
        )
    return {
        "title": title,
        "summary": summary,
        "estimated_minutes": estimated_minutes,
        "requires_coding_evidence": requires_coding_evidence,
        "content": {
            "source": "academy",
            "learning_loop": [
                "Build intuition",
                "Step through dry run",
                "Compare brute force vs optimal",
                "Check edge cases",
                "Solve practice problems",
            ],
            "why_it_exists": intuition,
            "concept_paragraphs": [p for p in [why_it_works, *(concept_paragraphs or [])] if p],
            "analogy": key_insight or intuition,
            "syntax_variations": [],
            "tables": tables or [],
            "demos": demos,
            "common_mistakes": [],
            "dry_run_steps": dry_run_steps or [],
            "comparison": comparison,
            "edge_cases": edge_cases or [],
            "complexity": {
                "time": time_complexity or (optimal["time"] if optimal else ""),
                "space": space_complexity or (optimal["space"] if optimal else ""),
            },
            "linked_problem_slugs": linked_problem_slugs or [],
            "guided_exercises": guided_exercises or [],
            "independent_exercises": independent_exercises or [],
            "assessment_items": assessment_items or [],
            "official_links": [],
        },
    }
