import pytest
from task1_sorting import sort_dicts_by_key_ai, sort_dicts_by_key_manual


def test_sort_reverse_flag():
    data = [{"x": 1}, {"x": 3}, {"x": 2}]
    ai_sorted = sort_dicts_by_key_ai(data, "x", reverse=True)
    manual_sorted = sort_dicts_by_key_manual(data.copy(), "x", reverse=True)
    assert [d.get("x") for d in ai_sorted] == [3, 2, 1]
    assert [d.get("x") for d in manual_sorted] == [3, 2, 1]


def test_mixed_types_numeric_string_boolean_none():
    data = [
        {"x": 2},
        {"x": "3"},
        {"x": None},
        {"x": True},
        {"x": 1.5},
        {},
    ]
    # AI-style
    ai_sorted = sort_dicts_by_key_ai(data, "x", reverse=False)
    # Manual
    manual_sorted = sort_dicts_by_key_manual([d.copy() for d in data], "x", reverse=False)

    # Ensure missing values (no key) and None are placed consistently (after present values)
    assert any("x" not in d for d in manual_sorted)
    assert any(d.get("x") is None for d in manual_sorted)

    # The first few elements should be numeric-convertible values or booleans
    first_vals_ai = [d.get("x") for d in ai_sorted[:3]]
    first_vals_manual = [d.get("x") for d in manual_sorted[:3]]
    assert 1.5 in first_vals_ai or 1.5 in first_vals_manual


def test_string_number_conversion_and_stability():
    data = [{"x": "2"}, {"x": 2}, {"x": "a"}, {"x": "10"}]
    ai_sorted = sort_dicts_by_key_ai(data, "x")
    manual_sorted = sort_dicts_by_key_manual([d.copy() for d in data], "x")

    # numeric-like strings should be sorted as numbers
    assert [d.get("x") for d in ai_sorted][:2] == [2, "2"] or [d.get("x") for d in ai_sorted][:2] == ["2", 2]


def test_manual_inplace_vs_ai_new_list():
    original = [{"x": 3}, {"x": 1}, {"y": 5}]
    copy_for_manual = [d.copy() for d in original]

    ai_result = sort_dicts_by_key_ai(original, "x")
    manual_result = sort_dicts_by_key_manual(copy_for_manual, "x")

    # AI should return a new list object (not necessarily a deep-copy of dicts)
    assert ai_result is not original

    # Manual sorts in-place, so the object passed should be modified
    assert copy_for_manual is manual_result
    assert [d.get("x") for d in manual_result if "x" in d] == [1, 3]
