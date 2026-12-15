# [2026.12.15] SS01 STAGE 1: PDF에서 검색 근거까지, 유사도 1등이 정답은 아니다

SS01 Deep Agents 특강 STAGE 1(SafetyMate)의 주제는 "PDF에서 검색 근거까지"다. 공공 PDF 7개를 받아 쪽 단위로 읽고, 청크로 나눠 임베딩한 뒤 pgvector에 저장하고, 유사도 검색으로 근거를 꺼내는 데까지 갔다. 작업 폴더는 앞 글에서 만든 `starter-kit` 환경이고, 최종 상태는 **LIVE_PASS**(`STEP 1: PASS` + `STEP 1 LIVE: PASS`)다. 앞서 정리한 Document와 Text Splitter(chunk_id), Embedding과 Vector Store(적재 상태), 코사인 거리 내용과 이어지는 실습이다. 이 글은 S1-1~S1-6 순서대로 정리하고, Live 검색 결과는 8절에서 따로 읽는다. 비밀번호와 API 키는 이 글에 적지 않았다.

## 오늘의 한 줄 정리

**PDF가 검색 근거가 되기까지는 받기 → 쪽 단위 로딩 → 청크 → 임베딩 → pgvector 저장 → 유사도 검색의 여섯 단계다.** 그리고 **유사도 1등이 정답은 아니다.** 검색 결과는 근거 "후보"이고 원문을 열어 사람이 확인해야 한다.

## 1. 한눈에 보기: S1-1~S1-6 여섯 단계

![한눈에 보기: S1-1~S1-6 여섯 단계](1215-PDF%EC%97%90%EC%84%9C-%EA%B2%80%EC%83%89-%EA%B7%BC%EA%B1%B0%EA%B9%8C%EC%A7%80-%EC%97%AC%EC%84%AF-%EB%8B%A8%EA%B3%84.png)


| 단계 | 내용 | 작성 코드 | 결과 |
|---|---|---|---|
| 준비 | 위치, 환경 확인 | - | `CHECK-ENV: PASS` |
| S1-1 | 공공 PDF 7개 받기 + SHA-256 확인 | - | `FETCH: PASS — 7/7` |
| S1-2 | 페이지별 텍스트 로딩 | TODO 1-1 (`loader.py`) | `TODO 1-1: PASS` |
| S1-3 | 청크 분할 + 메타데이터 | TODO 1-2 (`chunker.py`) | `TODO 1-2: PASS`, `INSPECT: PASS — 청크 5개` |
| S1-4 | 임베딩 API 호출 | TODO 1-3 (`embedder.py`) | `TODO 1-3: PASS` |
| S1-5 | pgvector 저장 + Live 색인 | TODO 1-4 (`indexer.py`) | `TODO 1-4: PASS`, `INDEX: PASS — 청크 35개` |
| S1-6 | 유사도 검색 + 근거 정리 | TODO 1-5a, **1-5b 직접 작성** (`retrieval.py`) | `STEP 1: PASS`, `STEP 1 LIVE: PASS` |

단계마다 만들어지는 것을 이어 보면 다음과 같다.

```text
공공 PDF 7개 (S1-1)
  → 페이지별 텍스트, 개인정보 가림 (S1-2)
  → 청크 35개와 chunk_id (S1-3)
  → 1536차원 벡터 (S1-4)
  → pgvector 저장 (S1-5)
  → 유사도 검색과 근거 (S1-6)
```

- 시작 전에는 작업 폴더 위치, `Set-ExecutionPolicy -Scope Process Bypass -Force`(새 터미널마다 1번), `check-env.ps1`을 먼저 확인했다.

## 2. S1-1 공공 PDF 원문 받기

```powershell
.\scripts\fetch-corpus.ps1 -Sample
```

| ID | 문서 | 결과 |
|---|---|---|
| D05 | 안전난간 및 지붕 위험방지 | DOWNLOADED, sha256 OK |
| D06 | 50억원 이상 시공현장 자율점검표 | DOWNLOADED, sha256 OK |
| D08 | 최근 건설현장 사망사고 사례 | DOWNLOADED, sha256 OK |
| D12 | 비계 안전조치 | DOWNLOADED, sha256 OK |
| D13 | 추락에 의한 위험방지 | DOWNLOADED, sha256 OK |
| D15 | 건설현장 추락사고 예방 자율점검표 | DOWNLOADED, sha256 OK |
| D17 | 데크플레이트 사고예방 | DOWNLOADED, sha256 OK |

- 저장 위치는 `data\corpus\pdf`다.
- **`sha256 OK`는 강의 원본과 같은 파일이라는 뜻**이다. `data\corpus\manifest.json`의 지문과 비교한다. 앞서 정리한 "해시가 같다 = 파일 바이트가 같다"와 같은 이야기다.

## 3. S1-2 문서 로딩 (TODO 1-1)

TODO 1-1은 `backend\app\indexing\loader.py`의 `load_pdf` 함수다.

```python
    for i, page in enumerate(reader.pages, 1):          # 페이지 번호는 1부터
        try:
            raw = page.extract_text() or ""
        except Exception as exc:  # noqa: BLE001 — 손상 페이지는 기록만 하고 건너뛴다
            doc.error_pages.append({"page": i, "error": type(exc).__name__})
            continue
        text, hits = redact(normalize(raw))             # 정규화 → 개인정보 가림
        for k, v in hits.items():
            doc.pii_hits[k] = doc.pii_hits.get(k, 0) + v
        if len(text) < MIN_PAGE_CHARS:                  # 거의 빈 페이지(이미지 전용 등)
            doc.empty_pages.append(i)
            continue
        doc.pages.append(PageRecord(document_id, i, text))
```

- 하는 일은 텍스트 추출 → 정규화 → **개인정보 가림** → 30자 미만 빈 쪽 제외 → `PageRecord(문서ID, 쪽, 텍스트)` 순서다.
- **손상된 페이지는 멈추지 않고 기록만 하고 건너뛴다.** 이미지만 있는 쪽처럼 글자가 거의 없는 쪽도 따로 기록한다.
- 결과는 `TODO 1-1: PASS`, `D05 전체 4쪽, 텍스트 있는 쪽 4, 빈 쪽 [], 개인정보 가림 없음`이었다. 뒤에 나온 `[TODO 1-2]` 오류는 아직 다음 TODO를 안 해서 나는 정상 오류다.

## 4. S1-3 청킹과 메타데이터 (TODO 1-2)

![S1-3 청킹과 메타데이터 (TODO 1-2)](1215-D05-%EC%AA%BD%EB%B3%84-%EA%B8%80%EC%9E%90-%EC%88%98%EC%99%80-%EC%B2%AD%ED%81%AC.png)


TODO 1-2는 `backend\app\indexing\chunker.py`의 `chunk_page` 함수다.

```python
    return [Chunk(chunk_id=f"{page.document_id}-p{page.page:03d}-c{i:02d}", document_id=page.document_id,
                  page=page.page, ordinal=i, text=t, content_hash=content_hash(t))
            for i, t in enumerate(chunks)]
```

- 청크는 최대 800자, 겹침 120자다 (분할 코드는 이미 제공됨).
- `chunk_id` 형식은 `<문서ID>-p<쪽 3자리>-c<순번 2자리>`다. 예를 들면 `D05-p001-c00`이다.
- `content_hash`가 있어서 **내용이 같으면 다시 임베딩하지 않아** 비용을 아낀다.

결과는 `TODO 1-2: PASS`, `INSPECT: PASS — 청크 5개`였다. D05의 쪽별 결과는 다음과 같다.

| 쪽 | 글자 수 | 청크 |
|---|---|---|
| p.1 | 630자 | 1개 (`D05-p001-c00`) |
| p.2 | 725자 | 1개 (`D05-p002-c00`) |
| p.3 | 841자 | **2개** (`c00`, `c01`), 800자를 넘어서 나뉨 |
| p.4 | 645자 | 1개 (`D05-p004-c00`) |

- 앞서 Document와 Text Splitter를 정리할 때 본 chunk_id는 sha256 지문이었고, 여기서는 사람이 읽을 수 있는 `문서-쪽-순번` 형식이다. 대신 내용 변화는 `content_hash`로 따로 잡는다. 이 비교는 내 정리다.

## 5. S1-4 임베딩 호출 (TODO 1-3)

TODO 1-3은 `backend\app\indexing\embedder.py`의 `Embedder._call`이다(들여쓰기 **16칸**, `try:` 블록 안).

```python
                r = self.client.embeddings.create(model=self.model, input=texts)
                self.stats.calls += 1                                  # 호출 수 기록
                self.stats.prompt_tokens += r.usage.prompt_tokens      # 사용 토큰 기록(비용 확인용)
                return [d.embedding for d in sorted(r.data, key=lambda d: d.index)]   # 입력 순서대로 정렬
```

- 청크 여러 개를 **한 번에 묶어서** 호출한다.
- **응답 순서를 믿지 않고 `index`로 정렬한다.** 청크와 벡터가 섞이지 않게 하기 위해서다.
- 자동 검사는 가짜 클라이언트를 써서 **비용이 없다.**

## 6. S1-5 pgvector 저장과 Live 색인 (TODO 1-4)

![S1-5 pgvector 저장과 Live 색인 (TODO 1-4)](1215-content-hash%EB%A1%9C-%EB%8B%A4%EC%8B%9C-%EC%8B%A4%ED%96%89%ED%95%98%EB%A9%B4-%EB%B9%84%EC%9A%A9-0.png)


TODO 1-4는 `backend\app\indexing\indexer.py`의 `store_chunks` 함수다.

```python
    if len(chunks) != len(vectors):
        raise ValueError(f"청크 {len(chunks)}개와 벡터 {len(vectors)}개의 수가 다릅니다.")
    for c, v in zip(chunks, vectors):
        conn.execute(UPSERT_CHUNK_SQL,
                     (c.chunk_id, c.document_id, c.page, c.ordinal, c.text, c.content_hash, v, model_name))
    return len(chunks)
```

```powershell
.\scripts\check-step.ps1 -Step 1 -Todo 1-4
.\scripts\index-corpus.ps1 -Sample      # 처음으로 실제 OpenAI API 호출
```

- 결과는 `TODO 1-4: PASS`, `INDEX: PASS — 청크 35개, 임베딩 35개, 이번에 임베딩 35개(토큰 19133), 5.68초`였다.
- **다시 실행하면 `skipped_existing: 35`, 비용 0**이다. 같은 `content_hash`는 다시 임베딩하지 않는다. 앞서 적재 상태를 정리할 때 본 DUPLICATE와 같은 생각이다.
- 저장 전에 **청크 수와 벡터 수가 같은지** 먼저 확인하고, 다르면 저장하지 않고 멈춘다.

DBeaver(`ss01_student` 연결)에서 직접 확인한 것은 다음과 같다.

| 확인 | SQL이 보는 것 | 결과 |
|---|---|---|
| 1 | pgvector 버전 | (노트에 결과 기록 없음) |
| 2 | 활성 청크 수, 임베딩 있는 수, 누락 수, 문서 수 | `with_embedding 35`, `missing 0`, `docs 7` |
| 3 | 문서별 청크 수 (documents LEFT JOIN chunks) | (노트에 결과 기록 없음) |
| 4 | 벡터 차원과 임베딩 모델 (한 줄이어야 정상) | `1536`, `text-embedding-3-small`, `35` 한 줄 |

- 4번이 **한 줄**이어야 하는 이유는, 차원이나 모델이 섞이면 서로 비교할 수 없는 벡터가 같이 들어 있다는 뜻이기 때문이다. 이 설명은 내 정리다. (앞서 Embedding과 Vector Store를 정리할 때 본 "같은 설문지를 써야 칸끼리 비교할 수 있다"는 이야기다.)

## 7. S1-6 유사도 검색 (TODO 1-5a, 1-5b)

두 TODO 모두 `backend\app\retrieval.py`에 있다.

### TODO 1-5a: `search_sql` (강의안 코드)

```sql
SELECT nn.chunk_id, nn.document_id, d.title, d.publisher, d.category, nn.page, nn.text, d.source_url,
       1 - nn.dist AS score
FROM (
  SELECT c.chunk_id, c.document_id, c.page, c.content AS text, c.embedding <=> %(q)s::vector AS dist
  FROM chunks c
  WHERE c.retired_at IS NULL AND c.embedding IS NOT NULL
    AND (%(documents)s::text[] IS NULL OR c.document_id = ANY(%(documents)s::text[]))
  ORDER BY c.embedding <=> %(q)s::vector
  LIMIT %(k)s
) nn JOIN documents d USING (document_id)
ORDER BY nn.dist
```

- `<=>`는 pgvector의 **코사인 거리**다 (0에 가까울수록 비슷하다).
- 안쪽 SELECT가 가까운 k개를 고르고, 바깥에서 문서 제목과 출처를 붙인다.
- `score = 1 - 거리`다 (1에 가까울수록 비슷하다).

### TODO 1-5b: `to_evidence` (직접 작성)

```python
    return [Evidence(**{**r, "score": round(float(r["score"]), 4)}) for r in rows if float(r["score"]) >= min_score]
```

- 각 행을 `Evidence`로 바꾸고, score는 float로 바꿔 소수 4자리로 반올림한다.
- `min_score`(0.45) **미만은 버린다** (같으면 남긴다). 순서는 유지한다.
- **근거가 없으면 에이전트는 HOLD(보류)로 판단한다.** 앞서 Agent 워크플로우를 정리할 때 본 HOLD와 같다.

### 검사와 Live 실행

```powershell
.\scripts\check-step.ps1 -Step 1
.\scripts\knowledge.ps1 -Search "비계 작업발판 안전난간 설치 기준"
.\scripts\check-step.ps1 -Step 1 -Live
```

결과는 `STEP 1: PASS (6 passed)`, `SEARCH: PASS — 5개`, `STEP 1 LIVE: PASS — 기대 문서(D05, D06, D12, D13, D15) 결과 5개`였다.

## 8. Live 검색 결과 읽기: 직접 근거는 2위와 5위였다

![Live 검색 결과 읽기: 직접 근거는 2위와 5위였다](1215-Live-%EA%B2%80%EC%83%89-%EC%88%9C%EC%9C%84%EC%99%80-%EC%A7%81%EC%A0%91-%EA%B7%BC%EA%B1%B0.png)


질문은 "비계 작업발판 안전난간 설치 기준"이다.

| 순위 | 점수 | 출처 | 질문에 직접 답하나? |
|---|---|---|---|
| 1 | 0.585 | D13 p.6 | 주제만 비슷하다 (지붕 작업 이야기) |
| 2 | 0.572 | **D05 p.1** | 직접 근거 (난간 구조 그림과 명칭) |
| 3 | 0.567 | D15 p.2 | 점검표 (설치 상태 점검) |
| 4 | 0.562 | D13 p.2 | 추락 방지 일반 규정 |
| 5 | 0.549 | **D05 p.2** | 직접 근거 ("발끝막이판 10cm 이상") |

- **유사도 1등이 정답은 아니다.** 직접 근거는 2위와 5위였다. 점수 차이도 0.585~0.549로 작다.
- 검색 시간은 질의 임베딩 약 650ms(API 호출), DB 검색 3~7ms(pgvector)였다. **느린 쪽은 검색이 아니라 질문을 벡터로 바꾸는 API 호출**이다.
- LangSmith 개인 프로젝트에 `ss01_retrieval` 실행으로 기록됐다.

## 9. 트러블슈팅

| 증상 | 원인 | 해결 |
|---|---|---|
| `check-step.ps1`에서 "시험 DB에 연결할 수 없습니다(OperationalError)" | 자동 검사는 시험용 DB `ss01_student_test`를 따로 쓴다. 없으면 스크립트가 만들려 하지만, 한글 로케일(`Korean_Korea.949`) 때문에 "DB 없음" 메시지를 알아보지 못해 실패 (앞 글 STEP 00의 `ss01_student_offline`과 같은 문제) | DBeaver에서 `postgres` DB에 연결해 `CREATE DATABASE ss01_student_test;` 직접 실행 |
| 코드를 고쳤는데 검사가 그대로 실패 | VS Code에서 저장(`Ctrl + S`)을 안 했거나, `raise NotImplementedError(...)` 줄을 지우지 않고 남겨 둠 | 탭의 ● 표시가 사라졌는지, `raise` 줄을 지웠는지 확인하고 다시 검사 |
| 검사 결과에 `2 skipped` | 선택 심화(PDF 표·그림) 검사인데 `pdfplumber`가 없어서 건너뜀. 기본 실습과 무관 | (선택) 심화 패키지 설치 후 skipped가 사라짐. `pdfplumber 0.11.11`, `langchain-community 0.4.2`, `langchain-text-splitters 1.2.0`, `pip check` 이상 없음 |

### 검사 출력 읽는 법

```text
  PASS  TODO 1-4   (1/1 통과)       ← 이 TODO의 검사 1개 중 1개 통과
1 passed, 197 deselected in 1.82s   ← 1개 실행·통과, 관계없는 197개는 이번에 안 고름
```

- 판정 기준은 `TODO x-x: PASS`와 `STEP 1: PASS` 줄이다. `deselected`는 실패가 아니라 이번에 고르지 않은 검사다.

## 10. 다음에 할 것

- (선택) 검색 품질 기록표: `record.ps1 -Template`, `knowledge.ps1 -Search "..." -QuestionId Q01 -Record outputs\records\retrieval.jsonl`
- (선택 심화) PDF 표·그림 처리 `extras.ps1`, LangChain 비교 `hackathon.ps1` (심화 패키지는 설치 완료)
- STAGE 2 강의안 진행

## 11. 헷갈렸던 점

- **유사도 1등 ≠ 정답 근거.** 점수는 질문과의 거리일 뿐이라 원문을 열어 확인한다.
- **`min_score`와 같은 점수는 남긴다.** "미만"만 버린다.
- **응답 순서를 믿지 않는다.** 임베딩 결과는 `index`로 다시 정렬한다.
- **고쳤는데 그대로 실패하면 저장과 `raise` 줄부터 본다.**
- **한글 로케일 문제는 앞 글(STEP 00)과 같은 모양으로 다시 나왔다.** 스크립트가 DB를 자동으로 만들려다 실패하면 DBeaver에서 직접 만든다.
