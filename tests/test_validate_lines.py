import pytest

from validate_lines import validate_lines


# --- Phase 1: 입력 검증 (T-6, T-7, T-8) ---


def test_3x3_grid_raises_value_error():  # T-6 / AC-6
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    with pytest.raises(ValueError):
        validate_lines(grid)


def test_5_rows_raises_value_error():  # T-6a / AC-6
    grid = [[0] * 4 for _ in range(5)]

    with pytest.raises(ValueError):
        validate_lines(grid)


def test_row_length_3_raises_value_error():  # T-6b / AC-6
    grid = [
        [1, 2, 3],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(ValueError):
        validate_lines(grid)


def test_empty_grid_raises_value_error():  # T-6c / AC-6
    with pytest.raises(ValueError):
        validate_lines([])


def test_none_in_grid_raises_type_error():  # T-7 / AC-6
    grid = [
        [None, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(TypeError):
        validate_lines(grid)


def test_float_in_grid_raises_type_error():  # T-7a / AC-6
    grid = [
        [3.0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(TypeError):
        validate_lines(grid)


def test_value_17_raises_value_error():  # T-8 / AC-6
    grid = [
        [17, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(ValueError):
        validate_lines(grid)


def test_value_negative_raises_value_error():  # T-8a / AC-6
    grid = [
        [-1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(ValueError):
        validate_lines(grid)


# --- Phase 2: status 핵심 (기존) ---


def test_complete_grid_r2_c2_sum_35_returns_fail():  # T-5 패턴 / AC-3
    # Arrange — PRD 완성 격자, 1-based (2,2)=[1][1] 셀 10→11 → R2·C2 합 35
    grid = [
        [16, 3, 2, 13],
        [5, 11, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"
    assert {"kind": "row", "index": 1, "sum": 35} in result["failed_lines"]
    assert {"kind": "col", "index": 1, "sum": 35} in result["failed_lines"]
