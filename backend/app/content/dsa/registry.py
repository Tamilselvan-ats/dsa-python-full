"""Aggregates all 16 DSA Academy modules and the curated problem library."""

from app.content.dsa.part1_linear import MODULES_1_TO_6
from app.content.dsa.part2_trees_heaps_tries_greedy_bt import MODULES_7_TO_11
from app.content.dsa.part3_graphs_dp_bits_patterns import MODULES_12_TO_16
from app.content.dsa.problems import DSA_PROBLEMS

ALL_DSA_MODULE_CONTENT: dict[str, list[dict]] = {
    **MODULES_1_TO_6,
    **MODULES_7_TO_11,
    **MODULES_12_TO_16,
}

__all__ = ["ALL_DSA_MODULE_CONTENT", "DSA_PROBLEMS"]
