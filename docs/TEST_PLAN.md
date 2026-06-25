# MagicSquare — Test Plan

**버전:** 0.1 (Draft)  
**범위:** `validate_lines` — MVP 1슬라이스  
**기준 문서:** [README.md](../README.md), [PRD v0.1](PRD.md)  
**상태:** PRD Acceptance Criteria·테스트 케이스(T-1~T-8)에 대한 실행 계획

---

## 1. 목적

본 문서는 `validate_lines` 함수의 **pytest 기반 검증 범위·우선순위·케이스 매핑**을 정의한다.

| 목표 | 설명 |
|------|------|
| 계약 검증 | PRD §4 R-G-I-O, §5 `status` 상태 머신, 출력 `dict` 필드가 구현과 일치하는지 확인 |
| 회귀 방지 | 행·열 합 판정 로직 변경 시 `pass` / `fail` / `incomplete` 우선순위가 깨지지 않도록 함 |
| TDD 가이드 | RED → GREEN → REFACTOR 사이클에서 **어떤 테스트를 언제 추가할지** 순서를 제시 |

**비목적:** 대각선·중복·솔버·UI·LMS 연동 테스트는 본 문서 범위 밖 (PRD §8).

---

## 2. 테스트 환경

| 항목 | 값 |
|------|-----|
| 언어 | Python 3.x |
| 프레임워크 | pytest |
| 설정 | `pyproject.toml` — `pythonpath = ["src"]` |
| 대상 모듈 | `src/validate_lines.py` |
| 테스트 위치 | `tests/test_validate_lines.py` |
| 실행 명령 | `pytest` (가상환경 활성화 후) |

**의존성 제약 (AC-2, AC-8):** `numpy`, 외부 라이브러리 없이 표준 라이브러리 + pytest만 사용.

---

## 3. 도메인 전제 (테스트 공통 Arrange)

모든 정상 입력 테스트는 아래 전제를 만족하는 `grid: list[list[int]]`를 사용한다.

| 규칙 | 값 | 위반 시 기대 |
|------|-----|-------------|
| 격자 크기 | 4 × 4 | `ValueError` |
| 원소 타입 | `int` | `TypeError` |
| 원소 범위 | `0` ~ `16` | `ValueError` |
| 빈칸 | `0` | — |
| 마법 상수 | `34` | 출력 `magic_constant` |

**10선 식별 (참고용, MVP 검사 범위는 8선)**

| ID | 의미 | `validate_lines` 검사 |
|----|------|----------------------|
| R1~R4 | 가로 행 (index 0~3) | ✅ |
| C1~C4 | 세로 열 (index 0~3) | ✅ |
| D1, D2 | 대각선 | ❌ (후속 `validate_diagonals`) |

---

## 4. 테스트 전략

### 4.1 TDD 사이클

| 단계 | 수정 허용 | 목표 |
|------|-----------|------|
| **RED** | `tests/`만 | 실패하는 테스트 추가 |
| **GREEN** | `src/`만 | 테스트 통과에 필요한 최소 구현 |
| **REFACTOR** | `src/` (동작 유지) | 중복 제거·가독성 개선, 테스트 통과 유지 |

**금지:** assert 완화, `@pytest.mark.skip`, `xfail`, 기대값 변경으로 RED 회피.

### 4.2 테스트 설계 원칙

1. **한 테스트 = 한 관심사** — `status` 판정과 입력 검증(예외)은 별도 테스트로 분리.
2. **Arrange-Act-Assert** — 기존 `test_validate_lines.py` 패턴 유지.
3. **명명 규칙** — `test_<상황>_<기대결과>` 또는 PRD 케이스 ID 주석 (`# T-3 / AC-3`).
4. **우선순위** — PRD §6.3 표준 케이스(T-1~T-8) → 출력 계약 → 엣지 케이스.

### 4.3 권장 구현 순서 (TDD 로드맵)

```
[Phase 1] 입력 검증 (T-6, T-7, T-8, AC-6)
    ↓
[Phase 2] status 핵심 (T-1, T-2, T-3, T-4, T-5, AC-3~AC-5)
    ↓
[Phase 3] 출력 계약 (magic_constant, rows, cols, failed_lines)
    ↓
[Phase 4] 상태 머신 우선순위·엣지 케이스
    ↓
[Phase 5] PRD 시나리오 (§7.1, §7.2, AC-7)
```

---

## 5. Acceptance Criteria → 테스트 매핑

| AC ID | 기준 (PRD §6.1) | 대응 테스트 | 상태 |
|-------|-----------------|-------------|------|
| AC-1 | 4×4 정수 격자, `0` 빈칸 → 예외 없이 `dict` 반환 | T-1, T-2, 출력 구조 테스트 | ⏳ |
| AC-2 | `sum(row)` / 열 합만으로 계산 | 구현 리뷰 + T-4 (대각선 틀려도 행·열 pass) | ⏳ |
| AC-3 | 완성 줄 합 ≠ 34 → `fail`, `failed_lines` 포함 | T-3, T-5, 기존 R2·C2 합 35 테스트 | ⏳ |
| AC-4 | 16칸 non-zero, 행·열 합 34 → `pass` | T-4, §7.1 시나리오 | ⏳ |
| AC-5 | 빈칸 있고 완성 줄 오류 없음 → `incomplete` | T-1, T-2, §7.2 시나리오 | ⏳ |
| AC-6 | 형식 오류 → `ValueError` / `TypeError` | T-6, T-7, T-8 + §6.1 보조 케이스 | ⏳ |
| AC-7 | 행·열만 맞춘 격자 → `pass` (대각선 무관) | T-4, §7.1 | ⏳ |
| AC-8 | 5분 내 실행 가능 (가설) | 수동 체크리스트 (§9) | 📋 수동 |

---

## 6. 표준 테스트 케이스 (PRD §6.3)

### T-1 — 전부 `0`

| 항목 | 내용 |
|------|------|
| **입력** | `[[0,0,0,0], [0,0,0,0], [0,0,0,0], [0,0,0,0]]` |
| **기대 `status`** | `incomplete` |
| **근거** | 모든 줄 `complete=False`, 오류 줄 없음 (AC-5) |
| **추가 assert** | `failed_lines == []`; 모든 `rows[].ok`, `cols[].ok` == `None` |

### T-2 — 한 행만 4칸 채움, 합 34

| 항목 | 내용 |
|------|------|
| **입력** | 한 행만 `[1, 16, 15, 2]` (합 34), 나머지 `0` |
| **기대 `status`** | `incomplete` |
| **근거** | 완성된 한 행은 `ok=True`, 빈칸 존재 (AC-5) |
| **추가 assert** | 해당 행 `complete=True`, `ok=True`, `sum=34` |

### T-3 — 한 행 4칸 채움, 합 33

| 항목 | 내용 |
|------|------|
| **입력** | 한 행만 `[1, 2, 3, 27]` (합 33), 나머지 `0` |
| **기대 `status`** | `fail` |
| **근거** | 완성 줄 합 ≠ 34 (AC-3) |
| **추가 assert** | `failed_lines`에 `{"kind": "row", "index": <해당행>, "sum": 33}` |

### T-4 — 16칸 채움, 행·열 모두 34 (대각선 틀려도)

| 항목 | 내용 |
|------|------|
| **입력** | PRD §7.1 격자 (주대각선 합 33) |
| **기대 `status`** | `pass` |
| **근거** | 행·열만 검사, 대각선 비범위 (AC-4, AC-7) |
| **추가 assert** | `magic_constant == 34`; 모든 `rows`/`cols` `complete=True`, `ok=True` |

```python
grid = [
    [16,  3,  2, 13],
    [ 5, 10, 11,  8],
    [ 9,  6,  7, 12],
    [ 4, 15, 14,  1],
]
```

### T-5 — 16칸 채움, 특정 열 합 ≠ 34

| 항목 | 내용 |
|------|------|
| **입력** | T-4와 유사하나 한 열 합만 34가 아님 |
| **기대 `status`** | `fail` |
| **근거** | 완성 열 오류 (AC-3) |
| **추가 assert** | `failed_lines`에 `kind=="col"` 항목 포함 |

### T-6 — `3×3` 격자

| 항목 | 내용 |
|------|------|
| **입력** | `len(grid) != 4` 또는 `len(row) != 4` |
| **기대** | `pytest.raises(ValueError)` |
| **근거** | AC-6, PRD §4 Input 전제 조건 |

**보조 케이스 (권장)**

| ID | 입력 | 기대 |
|----|------|------|
| T-6a | 행 개수 5 | `ValueError` |
| T-6b | 특정 행 길이 3 | `ValueError` |
| T-6c | 빈 리스트 `[]` | `ValueError` |

### T-7 — `None` 포함

| 항목 | 내용 |
|------|------|
| **입력** | 격자 내 임의 위치 `None` |
| **기대** | `pytest.raises(TypeError)` |
| **근거** | AC-6, `isinstance(v, int)` 위반 |

**보조 케이스 (권장)**

| ID | 입력 | 기대 |
|----|------|------|
| T-7a | `float` (예: `3.0`) | `TypeError` |
| T-7b | `bool` (예: `True`) | `TypeError` — `bool`은 `int` 서브클래스이므로 **구현 정책 명시 필요** |

### T-8 — 값 `17` 포함

| 항목 | 내용 |
|------|------|
| **입력** | 격자 내 `17` (또는 음수) |
| **기대** | `pytest.raises(ValueError)` |
| **근거** | AC-6, `0 <= v <= 16` 위반 |

**보조 케이스 (권장)**

| ID | 입력 | 기대 |
|----|------|------|
| T-8a | `-1` | `ValueError` |

---

## 7. 출력 계약 테스트

PRD §4 Output 필드별 검증 항목.

### 7.1 반환 타입·필수 키

정상 입력(T-2 등)에 대해:

```python
result = validate_lines(grid)
assert isinstance(result, dict)
assert set(result.keys()) == {
    "status", "magic_constant", "rows", "cols", "failed_lines"
}
```

### 7.2 `magic_constant`

| 조건 | 기대 |
|------|------|
| 모든 정상 입력 | `result["magic_constant"] == 34` |

### 7.3 `rows` / `cols` 항목 구조

각 항목은 `{"index": int, "sum": int, "complete": bool, "ok": bool | None}`.

| `complete` | `ok` 기대 |
|------------|-----------|
| `False` (행/열에 `0` 존재) | `None` |
| `True`, `sum == 34` | `True` |
| `True`, `sum != 34` | `False` |

**검증 포인트**

- `rows` 길이 4, `cols` 길이 4
- `index`는 0~3
- `sum`은 `sum(grid[r])` / 열별 합과 일치

### 7.4 `failed_lines`

| `status` | `failed_lines` |
|----------|----------------|
| `fail` | 비어 있지 않음; 각 항목 `kind`, `index`, `sum` 포함 |
| `pass` | `[]` |
| `incomplete` | `[]` |

**fail 시 내용 규칙**

- `complete == True` 이고 `sum != 34` 인 줄만 포함
- `kind`는 `"row"` 또는 `"col"`
- `sum`은 해당 줄의 실제 합

### 7.5 기존 구현 테스트 (참고)

현재 `tests/test_validate_lines.py`에 **완성 격자·R2·C2 동시 오류** 케이스가 있다.

- (2,2) 셀 변경 → R2·C2 합 35
- `status == "fail"`
- `failed_lines`에 row index 1, col index 1 각각 포함

→ T-3/T-5의 **다중 `failed_lines`** 패턴을 커버한다.

---

## 8. `status` 상태 머신 테스트

PRD §5 우선순위: **`fail` > `pass` > `incomplete`**

### 8.1 우선순위 매트릭스

| # | 상황 | 기대 `status` | 테스트 ID |
|---|------|---------------|-----------|
| 1 | 완성 행/열 중 합 ≠ 34 (빈칸 있어도) | `fail` | T-3, 복합 케이스 아래 |
| 2 | 16칸 non-zero, 모든 행·열 complete & sum==34 | `pass` | T-4 |
| 3 | 빈칸 있음, 완성 줄 오류 없음 | `incomplete` | T-1, T-2, §7.2 |

### 8.2 우선순위 엣지 케이스 (권장 추가)

| ID | 설명 | 기대 |
|----|------|------|
| SM-1 | 빈칸 **있음** + 완성 행 하나 합 ≠ 34 | `fail` (`incomplete` 아님) |
| SM-2 | 16칸 채움 + 행·열 모두 34 | `pass` |
| SM-3 | 빈칸 있음 + 완성 행·열 모두 34 | `incomplete` |
| SM-4 | 16칸 채움 + 행 하나라도 ≠ 34 | `fail` (`pass` 아님) |

### 8.3 PRD §7.2 시나리오 — 손풀이 중

```python
grid = [
    [16,  3,  0, 13],
    [ 5, 10, 11,  8],
    [ 9,  6,  0, 12],
    [ 4, 15, 14,  1],
]
```

| 기대 | 설명 |
|------|------|
| `status == "incomplete"` | (0,2), (2,2) 빈칸 |
| 완성된 행(예: row 1, 3) | `ok == True` |
| 미완성 행/열 | `complete == False`, `ok == None` |

---

## 9. 수동 검증 (AC-8)

AC-8(5분 내 첫 실행)은 자동화 대상이 아니다. 릴리스 전 체크리스트:

- [ ] `pip install` 외 추가 패키지 없음 (pytest는 개발용)
- [ ] `from validate_lines import validate_lines` 한 줄 import 성공
- [ ] README 예시 격자로 `validate_lines(grid)["status"]` 실행
- [ ] `None`/`numpy` 개념이 문서·코드에 등장하지 않음

---

## 10. 비범위 — 테스트하지 않음

PRD §8·README 로드맵 항목. **본 테스트 스위트에 포함하지 않는다.**

| 항목 | 후속 함수 |
|------|-----------|
| 주대각선·부대각선 합 | `validate_diagonals` |
| 1~16 중복·누락 | `validate_values` |
| 통합 채점 | `validate_all` |
| 자동 풀이 | — |
| CLI / UI / LMS | — |

**명시적 negative test:** T-4에서 대각선이 틀려도 `validate_lines`는 `pass` — 대각선 `fail`을 기대하는 테스트는 **작성하지 않음**.

---

## 11. 테스트 파일 구조 (권장)

```
tests/
└── test_validate_lines.py
    ├── TestInputValidation      # T-6~T-8, 보조 케이스
    ├── TestStatusIncomplete     # T-1, T-2, §7.2
    ├── TestStatusFail           # T-3, T-5, R2·C2 케이스, SM-1
    ├── TestStatusPass           # T-4, §7.1, SM-2
    ├── TestStatusPriority       # SM-1~SM-4
    └── TestOutputContract       # §7 출력 필드
```

> MVP 초기에는 단일 파일·플랫 함수로 시작해도 된다. 케이스 증가 시 클래스/모듈 분리.

---

## 12. 완료 기준 (Exit Criteria)

다음이 모두 충족되면 `validate_lines` MVP 테스트 완료로 본다.

- [ ] PRD §6.3 T-1 ~ T-8 자동 테스트 통과
- [ ] AC-1 ~ AC-7 대응 테스트 통과
- [ ] `pytest` 전체 green (경고·skip 없음)
- [ ] 출력 `dict` 계약(§7) assert 포함
- [ ] 상태 머신 우선순위 SM-1 ~ SM-4 통과
- [ ] 비범위(§10) 항목에 대한 테스트가 **없거나** negative로 명시됨

---

## 13. 후속 슬라이스 테스트 예고

README·PRD 로드맵 기준. **별도 Test Plan 문서에서 확장.**

| 우선순위 | 함수 | 핵심 테스트 방향 |
|----------|------|------------------|
| 1 | `validate_diagonals` | D1·D2 합 34, `validate_lines` pass 격자에서 대각선만 fail |
| 2 | `validate_values` | 1~16 각 1회, 범위 위반 |
| 3 | `validate_all` | LMS 피드백 문자열/구조와 1:1 매핑 |

---

## 14. 변경 이력

| 버전 | 날짜 | 변경 |
|------|------|------|
| 0.1 | 2026-06-25 | 초안 — README·PRD v0.1 기준 작성 |
