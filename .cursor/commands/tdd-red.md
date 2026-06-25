# tdd-red — `validate_lines` RED 단계 전용

**즉시 실행.** 사용자가 `/tdd-red`(또는 RED 단계 지시)를 입력했다. **실패하는 pytest만** 추가한다. 구현·통과는 GREEN에서 한다.

계약 SSOT: `docs/PRD.md`, `.cursorrules`

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시 다음 중 하나를 쓴다:

```
Phase: RED
```

---

## 범위

| 항목 | 내용 |
|------|------|
| **대상 함수** | `validate_lines` (`src/validate_lines.py`) |
| **수정 허용** | `tests/test_validate_lines.py` **만** |
| **검증 범위** | R1~R4, C1~C4 (8선). D1·D2·중복·솔버 **비범위** |
| **목표** | PRD·AC에 맞는 **실패 테스트** 1건 이상 추가 → `pytest` 전체 실행 → **의도된 FAIL** 확인 |

---

## AAA 절차 (Arrange → Act → Assert)

각 테스트는 **한 행동·한 기대**만 검증한다. RED에서는 **가장 단순한 미구현 계약**부터 쓴다.

### 1. Arrange (준비)

- 4×4 `grid: list[list[int]]`를 **리터럴**로 선언한다.
- 빈칸은 **`0`만** 사용 (`None`, `np.nan` 금지).
- 채워진 칸은 `1`~`16` (MVP는 중복 미검사).
- PRD §6.3 테스트 ID(T-1~T-8) 또는 AC-1~AC-6 중 **하나**에 대응시킨다.

### 2. Act (실행)

```python
result = validate_lines(grid)
```

- 입력 형식 오류(AC-6) 테스트는 `pytest.raises`로 **예외**를 Act로 둔다.

### 3. Assert (검증)

- **status:** `result["status"] == "pass" | "fail" | "incomplete"`
- **fail 시:** `result["failed_lines"]`에 `{"kind": "row"|"col", "index": int, "sum": int}` 포함
- **pass·incomplete 시:** `failed_lines == []`
- **magic_constant:** `result["magic_constant"]`는 SSOT `MAGIC_CONSTANT`(34)와 일치 — 리터럴 `34` 반복 assert 지양, `from constants import MAGIC_CONSTANT` 사용
- 필요 시 `rows`/`cols`의 `complete`, `ok`, `sum` 필드 assert (PRD Output 계약)

### RED 사이클 순서

1. PRD·`.cursorrules`에서 **다음 미커버 AC/T-ID** 확인
2. `tests/test_validate_lines.py`에 AAA 테스트 **1개** 추가 (함수명: `test_<행동>_<기대>`)
3. `pytest` **전체** 실행
4. **새 테스트 FAIL** + (기존 테스트가 있으면) 전체 결과 확인
5. 아래 **보고 형식**으로 채팅 보고 — GREEN·`src/` 수정은 하지 않는다

---

## pytest 예시

```python
import pytest

from validate_lines import validate_lines
from constants import MAGIC_CONSTANT


def test_all_zeros_returns_incomplete():  # T-1 / AC-5
    # Arrange
    grid = [[0, 0, 0, 0] for _ in range(4)]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "incomplete"
    assert result["magic_constant"] == MAGIC_CONSTANT
    assert result["failed_lines"] == []


def test_one_complete_row_sum_34_returns_incomplete():  # T-2
    grid = [
        [16, 3, 2, 13],  # sum 34, complete
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    result = validate_lines(grid)

    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []


def test_one_complete_row_sum_not_34_returns_fail():  # T-3 / AC-3
    grid = [
        [16, 3, 2, 12],  # sum 33
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    result = validate_lines(grid)

    assert result["status"] == "fail"
    assert result["failed_lines"] == [
        {"kind": "row", "index": 0, "sum": 33},
    ]


def test_full_grid_rows_cols_34_returns_pass_even_if_diagonal_wrong():  # T-4 / AC-4
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    result = validate_lines(grid)

    assert result["status"] == "pass"
    assert result["failed_lines"] == []


def test_full_grid_wrong_column_returns_fail():  # T-5
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 2],  # 열 3 합 ≠ 34
    ]

    result = validate_lines(grid)

    assert result["status"] == "fail"
    assert any(
        fl["kind"] == "col" and fl["index"] == 3 for fl in result["failed_lines"]
    )


def test_3x3_grid_raises_value_error():  # T-6 / AC-6
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    with pytest.raises(ValueError):
        validate_lines(grid)


def test_none_cell_raises_type_error():  # T-7
    grid = [
        [None, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(TypeError):
        validate_lines(grid)


def test_value_17_raises_value_error():  # T-8
    grid = [
        [17, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]

    with pytest.raises(ValueError):
        validate_lines(grid)
```

**규칙:** 한 RED 턴에 **테스트 1개**(또는 사용자가 지정한 AC 1건)만 추가. 이미 존재하는 시나리오는 중복 작성하지 않는다.

**검증 명령:**

```powershell
pytest
```

`-k`, `-x`, 특정 파일만 실행 등으로 실패를 숨기지 않는다.

---

## 금지 (RED)

| 금지 | 이유 |
|------|------|
| `src/` **어떤 파일도** 수정 (스텁·placeholder·`...`·`pass`·`NotImplementedError` 추가 포함) | GREEN 책임 |
| assert 완화·삭제·주석 처리 | 실패 회피 |
| `@pytest.mark.skip`, `xfail`, `pytest.skip` | 실패 회피 |
| 기대값 변경으로 RED 회피 | 계약 훼손 |
| `conftest.py`, `pyproject.toml` 수정 | RED 범위 밖 |
| `tests/`에 프로덕션 로직·헬퍼로 `validate_lines` 동작 구현 | GREEN 책임 |
| pytest 부분 실행으로 FAIL 숨김 | 전체 스위트가 진실 |

---

## 보고 형식 (채팅 응답)

RED 완료 후 아래 구조로 보고한다. **`Report/` 파일은 생성하지 않는다** (`/export` 별도).

```markdown
Phase: RED

## 요약
- **추가 테스트:** `test_<이름>` — PRD T-<n> / AC-<n> 대응
- **Arrange:** (grid 한 줄 요약 또는 핵심 조건)
- **Assert:** (기대 status·failed_lines·예외)

## pytest 결과
- 명령: `pytest`
- **새 테스트:** FAILED (의도됨) — `<실패 메시지 한 줄>`
- **전체:** `<N passed, M failed>` (또는 ERROR/import 실패 시 그 내용)

## 변경 파일
- `tests/test_validate_lines.py` (+N lines)

## 다음 단계
- GREEN: 위 FAIL을 통과시키는 **최소** `src/` 구현
```

**성공 기준:** 새 테스트가 **올바른 이유로** FAIL(또는 import 전 ERROR)이고, `src/` diff가 **없음**.
