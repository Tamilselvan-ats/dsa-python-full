"""Aggregates all 19 canonical Python handbook chapters."""

from app.content.python.part1_foundations import CHAPTERS_1_TO_5
from app.content.python.part2_collections_functions import CHAPTERS_6_TO_8
from app.content.python.part3_oop_errors_io import CHAPTERS_9_TO_12
from app.content.python.part4_iterators_decorators_stdlib import CHAPTERS_13_TO_15
from app.content.python.part5_runtime_testing_capstone import (
    APPENDIX_INDEX,
    CHAPTERS_16_TO_19,
    OFFICIAL_DOCS_LINKS,
)
from app.content.python.mini_projects import MINI_PROJECT_CONTENT

ALL_PYTHON_CHAPTER_CONTENT: dict[str, list[dict]] = {
    **CHAPTERS_1_TO_5,
    **CHAPTERS_6_TO_8,
    **CHAPTERS_9_TO_12,
    **CHAPTERS_13_TO_15,
    **CHAPTERS_16_TO_19,
}

__all__ = [
    "ALL_PYTHON_CHAPTER_CONTENT",
    "APPENDIX_INDEX",
    "MINI_PROJECT_CONTENT",
    "OFFICIAL_DOCS_LINKS",
]
