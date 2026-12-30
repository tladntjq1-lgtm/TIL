# TIL (Today I Learned)

부트캠프에서 공부한 내용을 주제별로 정리한 기록입니다.
Python 기초부터 SQL/PostgreSQL, Pandas 데이터 분석, Git/GitHub 협업, 프론트엔드(HTML/CSS/JS), 백엔드(FastAPI), Django, Next.js, AI/ML 이론, 실전 프로젝트까지의 학습 로그를 담고 있습니다.

## 📚 Python

- [01. 변수와 데이터형](python/01-variables-and-datatypes.md)
- [02. 연산자와 비교](python/02-operators-and-comparisons.md)
- [03. 문자열](python/03-strings.md)
- [04. 조건문과 반복문](python/04-conditionals-and-loops.md)
- [05. 함수](python/05-functions.md)
- [06. 모듈과 가상환경](python/06-modules-and-venv.md)
- [07. 딕셔너리](python/07-dictionaries.md)
- [08. 파일 입출력과 CSV](python/08-files-and-csv.md)
- [09. 예외 처리](python/09-exceptions.md)
- [10. 클래스와 객체](python/10-classes-and-objects.md)
- [11. 재귀와 쿼드트리 압축 문제](python/11-recursion-quadtree-compression.md)
- [12. 자주 헷갈리는 개념 모음 (퀴즈 오답노트)](python/12-python-quiz-notes.md)

## 🗄️ Database (SQL / PostgreSQL)

- [01. SQL 기초 - DDL/DML/DCL과 실행 순서](database/01-sql-basics-ddl-dml-dcl.md)
- [02. ERD와 테이블 관계 (1:N, N:M)](database/02-erd-and-relationships.md)
- [03. JOIN과 집합 연산](database/03-join-and-set-operations.md)
- [04. PostgreSQL 실습 (스키마/테이블/CRUD)](database/04-postgresql-practice.md)
- [05. 서브쿼리 (IN/NOT EXISTS, 인라인 뷰, 스칼라 서브쿼리)](database/05-subqueries.md)
- [06. SQL 분석과 pandas 교차 검증 (품질 검사, date spine, 읽기 전용 연결)](database/06-sql-analysis-and-pandas-cross-validation.md)

## 📊 Data Analysis (Pandas)

- [01. Pandas 기초와 DataFrame](data-analysis/01-pandas-basics-dataframe.md)
- [02. groupby, agg, value_counts](data-analysis/02-groupby-agg-value-counts.md)
- [03. 결측치, 이상치, 타입 변환](data-analysis/03-missing-values-outliers-typeconversion.md)
- [04. 타이타닉 데이터로 보는 EDA 전체 사이클](data-analysis/04-titanic-eda-workflow.md)
- [05. 로컬 데이터 분석 자동화 파이프라인 (API 수집 → 검증 → LLM 요약 → PDF)](data-analysis/05-local-analysis-automation-pipeline.md)

## 🔧 Git / GitHub

- [01. 개발 환경 세팅 (Git, VS Code, venv)](git-github/01-dev-environment-setup.md)
- [02. Git 기초 명령어와 3영역 모델](git-github/02-git-basics-commands.md)
- [03. 팀 협업 워크플로우 (브랜치, PR, 머지)](git-github/03-team-collaboration-workflow.md)

## 🧠 AI / ML 이론

- [01. 어텐션 메커니즘과 Seq2Seq의 병목 현상](ai-ml/01-attention-and-seq2seq-bottleneck.md)
- [02. 프롬프팅 기법 (Zero-shot / Few-shot / Fine-tuning)](ai-ml/02-prompting-techniques.md)
- [03. 경사하강법의 학습률과 과적합](ai-ml/03-gradient-descent-and-overfitting.md)
- [04. 선형 회귀와 손실 함수 (MSE/MAE)](ai-ml/04-linear-regression-and-loss-functions.md)
- [05. AI 활용 전략 (툴 스택, 데블스 애드버킷)](ai-ml/05-ai-tool-strategies.md)
- [06. AI 리터러시 (환각 현상, 인지 부채, SIFT 검증법, 데이터 편향성)](ai-ml/06-ai-literacy-hallucination-and-bias.md)
- [07. 환각의 3가지 유형, 지식 컷오프, 자동화 편향](ai-ml/07-hallucination-types-cutoff-and-automation-bias.md)
- [08. RAG 파이프라인 (인덱싱 단계 vs 질의 단계, chunk_overlap, 리트리버)](ai-ml/08-rag-pipeline-indexing-and-query.md)
- [09. RAG 첫 실습 (tokenize와 set, score, 출력 토큰 상한과 빈 응답)](ai-ml/09-rag-first-practice-and-api-output-limits.md)
- [10. 임베딩, 코사인 유사도, ANN, temperature=0](ai-ml/10-embedding-cosine-similarity-ann-and-temperature.md)
- [11. 청킹과 LangChain 텍스트 분할기 (RecursiveCharacterTextSplitter, chunk_overlap, Document)](ai-ml/11-chunking-and-langchain-text-splitters.md)
- [12. Tool Calling (요청과 실행의 분리, Allowlist, 인자 검증, Fixture vs Live, MCP 예습)](ai-ml/12-tool-calling-allowlist-and-validation.md)
- [13. VectorStore와 Retriever (as_retriever, Top-k, 코사인 거리, 범위 밖 질문의 점수)](ai-ml/13-vectorstore-retriever-and-cosine-distance.md)
- [14. MCP (Host/Client/Server, Tool/Resource/Prompt, stdio, 통신 성공 vs 도구 성공)](ai-ml/14-mcp-and-tool-connection-standard.md)
- [15. Agent 워크플로우 (Plan → Act → Check → Report, HOLD와 NOT_RUN)](ai-ml/15-agent-plan-act-check-report.md)
- [16. Agent의 State와 Memory (저장 ≠ 기억, 손상 파일 처리)](ai-ml/16-agent-state-and-memory.md)
- [17. Agent 평가, 관측, 비용 (측정한 것만 말하기)](ai-ml/17-agent-evaluation-observability-cost.md)
- [18. 하이브리드 검색 (pgvector, BM25와 IDF, RRF, 가중치, EnsembleRetriever)](ai-ml/18-hybrid-search-bm25-rrf-and-ensemble-retriever.md)
- [19. 질의 라우팅, 어휘 불일치, 검색 실패 분석](ai-ml/19-query-routing-and-retrieval-failure-analysis.md)
- [20. Advanced RAG 1일차 (기본 RAG 기준선, PDF 추출 비교, 해시, 승인 경계)](ai-ml/20-advanced-rag-day1-baseline-and-pdf-preparation.md)
- [21. 질의 라우팅 복습 (질의 유형 매핑, route_and_retrieve의 else 분기)](ai-ml/21-query-routing-code-and-vector-retriever.md)
- [22. Advanced RAG Chapter 01 마무리 (개인 스키마 적재, LIVE 질의, 평가, 배포)](ai-ml/22-advanced-rag-chapter01-personal-schema-live-and-deploy.md)
- [23. LangChain 기초 (Message, Prompt Template, Runnable, LCEL)](ai-ml/23-langchain-messages-prompt-and-lcel.md)
- [24. 어휘 불일치 (BM25 vs 벡터 검색의 결과 차이, 검색 실패 분석)](ai-ml/24-vocabulary-mismatch-bm25-vs-vector-failure-analysis.md)
- [25. Advanced RAG Chapter 02 (구조화 출력, batch·async·stream, 기존 서비스에 LCEL 연결)](ai-ml/25-advanced-rag-chapter02-lcel-structured-output-batch-and-integration.md)
- [26. RAG 오류 유형, 증분 갱신, Lost in the Middle](ai-ml/26-rag-failure-types-incremental-indexing-and-lost-in-the-middle.md)
- [27. Advanced RAG Chapter 03 (1) Document와 Text Splitter (고정 창 vs RCTS, chunk_id)](ai-ml/27-advanced-rag-chapter03-document-and-text-splitter.md)
- [28. Advanced RAG Chapter 03 (2) Embedding, Vector Store, 적재와 상태 관리](ai-ml/28-advanced-rag-chapter03-embedding-vectorstore-and-ingestion.md)
- [29. SS01 Deep Agents 특강 STEP 00 개발 환경 구축 (pgvector, .env, LangSmith 403, 한글 로케일)](ai-ml/29-ss01-deep-agents-environment-setup.md)
- [30. SS01 STAGE 1 PDF에서 검색 근거까지 (로딩, 청크, 임베딩, pgvector, 유사도 검색)](ai-ml/30-ss01-stage1-pdf-to-retrieval-evidence.md)
- [31. SS01 LangGraph 퀴즈 (State Reducer, compile/invoke, 고정 Edge, Citation Guard, 동등성 검증)](ai-ml/31-ss01-langgraph-state-reducer-and-query-graph-quiz.md)
- [32. SS01 퀴즈 (PGVector 테이블, Upsert, Command와 고정 Edge, Overwrite, APPROVAL_STALE)](ai-ml/32-ss01-pgvector-upsert-command-edge-overwrite-and-approval-stale-quiz.md)

## 🛠️ Backend (FastAPI)

- [01. FastAPI 기초: 요청 흐름, Parameter, Pydantic, 상태 코드](backend/01-fastapi-basics-and-request-parameters.md)
- [02. ASGI vs WSGI, 로그 레벨, logger.py 분리, --reload](backend/02-asgi-wsgi-logging-and-reload.md)
- [03. 타입 힌트와 Pydantic v2 (검증기, exclude_unset, 제네릭 응답)](backend/03-type-hints-and-pydantic-v2.md)
- [04. response_model, N+1 문제(joinedload), 멱등성](backend/04-response-model-n-plus-1-and-idempotency.md)
- [05. EC2 키 페어 권한(chmod 400), 스왑 메모리, 미들웨어 실행 순서](backend/05-ec2-key-pair-swap-and-middleware-order.md)
- [06. Agent HTTP API (상태 코드 vs 업무 상태 vs 답의 사실성, 422/HOLD, Swagger)](backend/06-fastapi-http-api-status-layers.md)

## 🌐 Django

- [01. 프로젝트 세팅과 DB 연동](django/01-project-setup-and-db-connection.md)

## 🎨 Front-end (HTML / CSS / JavaScript)

- [01. Flexbox, Grid, 반응형 레이아웃](frontend/01-flexbox-grid-and-responsive-layout.md)
- [02. JavaScript 기초: DOM 이벤트, 입력 검증, 함수·배열·객체](frontend/02-javascript-dom-functions-arrays.md)

## ⚛️ Next.js

- [01. App Router 동적 라우팅과 TypeScript 선택 속성](nextjs/01-app-router-and-typescript-basics.md)
- [02. React 컴포넌트·State와 FastAPI 회원 목록 연동 (fetch, useEffect, CORS)](nextjs/02-react-components-state-and-fastapi-integration.md)

## 🚀 Projects

- [출석 키오스크 + 얼굴 인식 시스템](projects/attendance-kiosk-face-recognition.md)
- [Brother RAG Agent 프로젝트 1일차 (하이브리드 검색, 거부 판정, FastAPI 서버 골격)](projects/brother-rag-agent-01-kickoff.md)
- [Brother RAG Agent 프로젝트 2~4일차 (인수인계 문서, 응답 규격 검증, 첫 공식 제출)](projects/brother-rag-agent-02-handoff-and-first-submission.md)
- [Brother RAG Agent 프로젝트 5일차 (지표 자동화, 캐시 키, 클라우드 배포)](projects/brother-rag-agent-03-metrics-cache-and-cloud.md)
- [Brother RAG Agent 프로젝트 6일차 (유료 Vercel 자동 배포, 대시보드)](projects/brother-rag-agent-04-vercel-auto-deploy-and-dashboard.md)
- [LH 청년 임대 공고 알림 비서 2일차 (승인 대기 저장, 게스트 분리, 벡터 거리, AWS Lightsail 배포)](projects/lh-housing-agent-01-approval-checkpoint-and-lightsail-deploy.md)

## ✍️ 블로그 글 모음

- [티스토리에 올린 글 66편 (그림 포함)](blog/README.md)

## 🤖 AI와 함께 공부하기

- [AI를 튜터로 활용하는 워크플로우](etc/ai-tutor-workflow.md)
