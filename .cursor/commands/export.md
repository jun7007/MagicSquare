# export — 세션 보고서·Transcript Export

**즉시 실행.** 사용자가 `/export`를 입력했다. **추가 질문 없이** 현재 대화록에서 주제를 자동 추출하고, `Report/`와 `Prompting/`에 규격 파일을 **직접 생성**한다.

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시:

```
Phase: EXPORT
```

---

## 1. 세션 번호 자동 결정

`Report/`와 `Prompting/` 폴더를 스캔해 **다음 세션 번호 `NN`**(2자리, `01`~`99`)을 결정한다.

| 규칙 | 내용 |
|------|------|
| **스캔 대상** | `Report/*.md`, `Prompting/*.md` |
| **번호 추출** | 파일명 선두 `(\d{2})\.` 패턴 (예: `01.`, `03.`) |
| **다음 번호** | 양쪽 폴더에서 찾은 최대값 + 1. 없으면 `01` |
| **충돌 방지** | `Report/NN.*`, `Prompting/NN.*`가 이미 있으면 번호를 올려 빈 슬롯 사용 |

**예외:** `01.MagicSquare_ProblemDefinition_Report.md`처럼 `01`이 이미 있으면 다음은 `02` (또는 `03` 등 기존 최대+1).

---

## 2. 생성 파일 (고정 2개)

| # | 경로 | 용도 |
|---|------|------|
| 1 | `Report/NN.REPORT.md` | 세션 요약 보고서 |
| 2 | `Prompting/NN.Export-Transcript.md` | 대화록 Transcript |

`NN`은 위에서 결정한 2자리 번호. **다른 경로·이름 사용 금지.**

---

## 3. 주제 자동 추출

현재 채팅 전체를 읽고 아래를 **추론**한다 (사용자에게 재질문하지 않음).

| 항목 | 추출 방법 |
|------|-----------|
| **세션 주제** | 사용자 요청·작업의 핵심 한 줄 (예: "validate_lines TDD RED", "Mom Test + R-G-I-O 설계") |
| **단계/페이즈** | Discovery / 설계 / TDD RED·GREEN·REFACTOR / 문서화 / 배포 등 |
| **핵심 결정·산출물** | 생성·수정된 파일, API 계약, 테스트 ID, 커밋·PR 등 |
| **다음 단계** | 미완료·후속 작업 2~4개 |
| **연관 문서** | `docs/PRD.md`, 이전 `Report/`, `README.md` 등 상대 링크 |

---

## 4. `Report/NN.REPORT.md` 규격

**참고 SSOT:** [Report/03.REPORT.md](../../Report/03.REPORT.md), [Report/01.MagicSquare_ProblemDefinition_Report.md](../../Report/01.MagicSquare_ProblemDefinition_Report.md)

### 필수 구조

```markdown
# MagicSquare — {세션 주제}

| 항목 | 내용 |
|------|------|
| **프로젝트** | MagicSquare (4×4 부분 마방진 검증 도구) |
| **단계** | {단계} |
| **보고서 생성일** | {YYYY-MM-DD} |
| **목적** | {이 세션을 아카이브하는 한 줄 목적} |

## 1. 요약

{3~8문장. 무엇을 했고, 왜 했으며, 결과·상태는 무엇인지.}

## 2. 핵심 결정·산출물

{표·목록으로 정리. TDD면 테스트 ID, 설계면 R-G-I-O·AC, 문서면 파일 목록 등}

## 3. 다음 단계

{번호 목록 2~4개}

**관련 Transcript:** [Prompting/NN.Export-Transcript.md](../Prompting/NN.Export-Transcript.md)

**연관 문서:** {기존 Report·PRD·README 상대 링크}

*본 문서는 Report/NN.REPORT.md — {세션 주제}({NN})입니다.*
```

### 작성 규칙

- **한국어** 본문
- 코드·API·도메인 상수는 프로젝트 SSOT(`.cursorrules`, `docs/PRD.md`)와 **일치**
- 추측·가설이면 **가설**로 명시 (Mom Test 등)
- 구현 미착수·테스트 FAIL 등 **현재 상태를 정직하게** 기록

---

## 5. `Prompting/NN.Export-Transcript.md` 규격

**참고 SSOT:** [Prompting/03.Export-Transcript.md](../../Prompting/03.Export-Transcript.md)

### 필수 구조

```markdown
# Export Transcript — NN

| 항목 | 내용 |
|------|------|
| **프로젝트** | MagicSquare |
| **Export 일시** | {YYYY-MM-DD} |
| **세션 주제** | {자동 추출 주제} |
| **관련 보고서** | [Report/NN.REPORT.md](../Report/NN.REPORT.md) |

---

## Turn 1 — User

{첫 사용자 메시지 요약 또는 핵심 인용}

---

## Turn 2 — Cursor

{첫 응답 요약: 질문·결정·작업}

---

{... Turn N까지 대화 순서대로 ...}

---

## 부록 (선택)

- 긴 Q&A·코드 스니펫·pytest 결과·파일 diff 요약
- `<details>` 접기 허용

---

*본 문서는 Prompting/NN.Export-Transcript.md — Export Transcript NN입니다.*
```

### Turn 작성 규칙

| 규칙 | 내용 |
|------|------|
| **순서** | 시간순. User ↔ Cursor 교대 |
| **압축** | 반복·잡담은 생략; **결정·명령·산출** 위주 |
| **User** | 원문 인용 또는 요약 (슬래시 명령·파일 경로는 **백틱**) |
| **Cursor** | 수행 작업, 생성 파일, pytest 결과, 커밋 해시 등 |
| **마지막 Turn** | 본 Export 요청(` /export` 또는 동등 지시)과 생성 파일 목록 |

---

## 6. 실행 절차

1. `Report/`, `Prompting/` 목록 확인 → `NN` 결정
2. 채팅 전체 스캔 → 주제·결정·산출물·다음 단계 추출
3. `Report/NN.REPORT.md` **Write**
4. `Prompting/NN.Export-Transcript.md` **Write**
5. 채팅에 아래 **보고 형식**으로 결과 보고

**금지:** 사용자에게 "어떤 주제로 할까요?" 등 추가 질문. 파일 1개만 생성. 번호 임의 변경.

---

## 7. 보고 형식 (채팅 응답)

```markdown
Phase: EXPORT

## 요약
- **세션 번호:** `NN`
- **세션 주제:** {한 줄}
- **생성 파일:**
  - `Report/NN.REPORT.md`
  - `Prompting/NN.Export-Transcript.md`

## 자동 추출 결과

| 항목 | 값 |
|------|-----|
| **핵심 산출** | {bullet} |
| **다음 단계** | {bullet} |

## 변경 파일
- `Report/NN.REPORT.md` (신규)
- `Prompting/NN.Export-Transcript.md` (신규)
```

**성공 기준:** 두 파일이 규격·상호 링크·동일 `NN`으로 디스크에 존재.

---

## 8. 네이밍 참고 (`01.XXX` 패턴)

| 유형 | 패턴 | 예시 |
|------|------|------|
| **세션 Export (본 명령)** | `NN.REPORT.md`, `NN.Export-Transcript.md` | `03.REPORT.md`, `03.Export-Transcript.md` |
| **주제별 보고서 (수동·별도 요청)** | `NN.{Topic}_Report.md` | `01.MagicSquare_ProblemDefinition_Report.md` |

본 `/export` 명령은 **세션 아카이브**용으로 위 표 첫 행 패턴을 사용한다. 주제별 장문 보고서(`01.XXX`)는 사용자가 **별도 지시**할 때만 생성.
