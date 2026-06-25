# red-test-plan — Layer별 RED 테스트 설계 (코드 미생성)

**즉시 실행.** 사용자가 `/red-test-plan`(또는 RED 설계 지시)를 입력했다. **테스트 플랜·표만** 작성한다. `tests/`·`src/` 파일은 **생성하지 않는다**. 실제 테스트 스켈레톤은 `/red-skeleton`에서 한다.

계약 SSOT: `docs/PRD.md`, `docs/TEST_PLAN.md`, `.cursorrules`

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시:

```
Phase: RED
```

메타데이터 한 줄 (사용자 지정 또는 추론):

```
Layer: {entity|application|infrastructure} | Track: {Logic|ECB}
```

---

## 범위

| 항목 | 내용 |
|------|------|
| **목표** | 이번 RED **묶음**(D-* ID)에 대한 C2C 추적·Track B 설계표·테스트 플랜·ECB/Mock 점검 |
| **수정 허용** | **없음** — 채팅 출력만. (명시적 요청 시 `.cursor/commands/` 등 명령 파일만) |
| **금지** | `tests/`·`src/` 생성·수정, GREEN/REFACTOR, skip/xfail, Domain Mock(Logic Track) |

---

## 입력 (사용자가 제공하거나 추론)

| 필드 | 예시 |
|------|------|
| RED 묶음 | `D-LOC-01 (FR-LOC-01)` |
| Layer | `entity` |
| Track | `Logic` |
| 테스트 파일 | `tests/entity/test_d_loc_01.py` |
| RED 묶음 Test ID 범위 | `D-LOC-01-01` ~ `D-LOC-01-03` |

---

## C2C 추적 — Rule 1~3

| Rule | 내용 |
|------|------|
| **Rule 1** | PRD **FR-*** 한 건 ↔ D-* RED 묶음 **1:1**. FR 문장·AC를 표에 **직접 인용** |
| **Rule 2** | Test ID마다 **Given / When / Then**은 FR 계약에서 **역추적** 가능해야 함 (임의 시나리오 금지) |
| **Rule 3** | 모든 Test ID에 **Invariant**(도메인 불변식) 명시 — 격자 4×4, 빈칸 `0`, 좌표 0-based 등 SSOT와 일치 |

**To-Do:** 판단이 필요한 항목 **1개만** (예: 좌표 체계, 순서 규칙, 경계값). 구현·코드 작성 To-Do 금지.

---

## 출력 형식 (채팅 — 4절 필수)

### 1. C2C 추적 (Rule 1~3)

- PRD **FR-*** 인용 (`docs/PRD.md` 섹션·표)
- To-Do 1개 (판단 포함)
- Test ID → Given / When / Then 표

### 2. Track B (D-*) RED 설계표

| Test ID | 대상 함수 | Given→Then | Invariant | Expected RED Failure |
|---------|-----------|------------|-----------|----------------------|

- **Track B** = Domain Logic Track (`D-*` ID)
- **Expected RED Failure:** 스텁·미구현·`ImportError` 등 **의도된** 실패 한 줄

### 3. 테스트 플랜

| 항목 | 내용 |
|------|------|
| 파일 | `tests/{layer}/test_{bundle}.py` |
| test 함수명 후보 | `test_{bundle_snake}_{scenario}` |
| conftest 픽스처 | G1·G2 등 **격자 리터럴만** (로직·헬퍼 금지) |
| pytest 명령 | 묶음 내 **대표 1건** `-v` (사용자 지정 우선) |
| RED 묶음 범위 | 이번 Test ID 목록 (예: 01~03) |

### 4. ECB·Mock 점검

| Track | 허용 | 금지 |
|-------|------|------|
| **Logic** | 실제 domain 함수/엔터티 호출 | Domain Mock, `unittest.mock`으로 도메인 대체 |
| **ECB** | (해당 시) emit·side-effect 검증 | Logic Track RED에서 ECB 테스트 혼입 |

**entity emit:** Logic Track RED에서 **E001~E005** 이벤트 emit/assert **금지**.

---

## 레이어·Track 참고

| Layer | 테스트 경로 | 대상 `src/` |
|-------|-------------|-------------|
| entity | `tests/entity/` | `src/entity/` |
| application | `tests/application/` | `src/application/` |
| (integration) | `tests/integration/` | 다중 모듈 |

| Track | ID 접두 | RED 초점 |
|-------|---------|----------|
| Logic | `D-*` | 순수 함수·엔터티 메서드 계약 |
| ECB | `E-*` | emit·handler (별도 RED 묶음) |

---

## 금지 (red-test-plan)

| 금지 | 이유 |
|------|------|
| `tests/`·`src/` 파일 생성·수정 | `/red-skeleton`·GREEN 책임 |
| GREEN / REFACTOR | 설계 단계 |
| skip / xfail / assert 완화 | 계약 훼손 |
| Logic Track에서 Domain Mock | Track B는 실구현 대상 |
| E001~E005 emit 테스트 | ECB Track 전용 |

---

## 완료 보고 (필수 마지막 줄)

설계표 4절 출력 후 **한 줄**:

```
/red-skeleton 으로 넘길 준비됐습니다.
```

---

## 다음 단계

1. **`/red-skeleton`** — 본 플랜대로 `tests/` 스켈레톤·conftest·실패 assert 추가 (여전히 `src/` 미수정)
2. **`pytest`** — 의도된 FAIL 확인
3. **GREEN** — `src/` 최소 구현
