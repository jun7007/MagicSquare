MAGIC_CONSTANT = 34


def _line_result(index, values):
    line_sum = sum(values)
    complete = 0 not in values
    ok = (line_sum == MAGIC_CONSTANT) if complete else None
    return {"index": index, "sum": line_sum, "complete": complete, "ok": ok}


def validate_lines(grid):
    if len(grid) != 4:
        raise ValueError("grid must be 4x4")

    for row in grid:
        if len(row) != 4:
            raise ValueError("each row must have length 4")
        for value in row:
            if not isinstance(value, int):
                raise TypeError("grid values must be int")
            if value < 0 or value > 16:
                raise ValueError("grid values must be between 0 and 16")

    rows = [_line_result(i, row) for i, row in enumerate(grid)]
    cols = [
        _line_result(j, [grid[i][j] for i in range(4)]) for j in range(4)
    ]

    failed_lines = []
    for row in rows:
        if row["complete"] and row["sum"] != MAGIC_CONSTANT:
            failed_lines.append(
                {"kind": "row", "index": row["index"], "sum": row["sum"]}
            )
    for col in cols:
        if col["complete"] and col["sum"] != MAGIC_CONSTANT:
            failed_lines.append(
                {"kind": "col", "index": col["index"], "sum": col["sum"]}
            )

    if failed_lines:
        status = "fail"
    elif all(row["complete"] for row in rows):
        status = "pass"
    else:
        status = "incomplete"

    return {
        "status": status,
        "magic_constant": MAGIC_CONSTANT,
        "rows": rows,
        "cols": cols,
        "failed_lines": failed_lines,
    }
