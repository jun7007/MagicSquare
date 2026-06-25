from validate_lines import validate_lines


def test_complete_grid_r2_c2_sum_35_returns_fail():  # T2 / AC-3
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
