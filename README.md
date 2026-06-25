# MagicSquare

4×4 **부분 마방진**을 손·코드로 다루는 학습자를 위한 검증 도구 프로젝트입니다.

가상 Mom Test에서 도출한 문제를 바탕으로, **작고 실행 가능한 검증 함수**부터 구현합니다. 완전한 솔버가 아니라 **“지금 행·열이 맞는지”** 를 즉시 판정하는 것이 MVP 목표입니다.

---

## 배경

| 항목 | 값 |
|------|-----|
| 격자 | 4 × 4 |
| 숫자 | 1 ~ 16 (각 한 번) |
| 마법 상수 | **34** (1~16 합 136 ÷ 4) |
| 빈칸 (MVP) | **`0`** — `sum(row)`로 바로 합산 가능 |

학습자가 행·열만 ✓ 표시하고 대각선을 빼먹거나, `None` vs `0` 표현에서 코드 진입을 포기하는 패턴을 줄이기 위해 **조건별로 분리된 검증**을 제공합니다.

---

## 현재 상태

| 구분 | 상태 |
|------|------|
| 문제 정의 | ✅ [Report/01.MagicSquare_ProblemDefinition_Report.md](Report/01.MagicSquare_ProblemDefinition_Report.md) |
| PRD (MVP 1슬라이스) | ✅ [docs/PRD.md](docs/PRD.md) |
| `validate_lines` 구현 | ⏳ 예정 |
| `validate_diagonals` | 📋 PRD 0.2 예고 |

> PRD·Report는 **가상 Mom Test 기반 가설 문서**입니다. 실사용자 검증 전입니다.

---

## MVP: `validate_lines`

행 4개·열 4개의 합이 마법상수 **34**인지 검사합니다. 대각선·중복·자동 풀이는 범위 밖입니다.

**입력**

```python
grid: list[list[int]]  # 4×4, 빈칸 = 0
```

**출력 (`status` 계약)**

| status | 의미 |
|--------|------|
| `pass` | 16칸 모두 채움, 모든 행·열 합 = 34 |
| `fail` | 빈칸 없이 채워진 행/열 중 합 ≠ 34 |
| `incomplete` | 빈칸이 남음, 완성된 줄에는 오류 없음 |

**예시 (풀이 진행 중)**

```python
grid = [
    [16,  3,  0, 13],
    [ 5, 10, 11,  8],
    [ 9,  6,  0, 12],
    [ 4, 15, 14,  1],
]

# validate_lines(grid)["status"] == "incomplete"
```

상세 R-G-I-O·성공 기준·테스트 케이스 → [docs/PRD.md](docs/PRD.md)

---

## 프로젝트 구조

```
MagicSquare/
├── README.md
├── Report/
│   └── 01.MagicSquare_ProblemDefinition_Report.md   # 문제 정의 (Mom Test)
├── docs/
│   └── PRD.md                                       # validate_lines PRD
└── .venv/                                           # Python 가상환경
```

---

## 개발 환경

**요구 사항:** Python 3.x

```powershell
# 가상환경 활성화 (Windows)
.\.venv\Scripts\Activate.ps1

# 테스트 (구현 후)
pytest
```

---

## 로드맵

| 우선순위 | 항목 | Mom Test 근거 |
|----------|------|---------------|
| 1 | `validate_lines` | 표현(`0`) + 부분 판정 (`pass`/`fail`/`incomplete`) |
| 2 | `validate_diagonals` | 주대각선 검산 누락 (P1) |
| 3 | `validate_values` | 1~16 중복·범위 (P4) |
| 4 | `validate_all` | LMS 채점 단위와 1:1 매핑 (P5) |

---

## 문서

- [Problem Definition Report](Report/01.MagicSquare_ProblemDefinition_Report.md) — 가상 Mom Test, P1~P5, JTBD
- [PRD v0.1](docs/PRD.md) — `validate_lines` 설계 및 Acceptance Criteria
