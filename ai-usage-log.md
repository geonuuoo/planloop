# AI Usage Log

## 1. Planner / Evaluator / Optimizer 구조 설계

- 사용 프롬프트:
  - "LLM 기반 에이전트 협업 구조를 활용한 반복 개선형 일정 생성 시스템에서 요청할 프롬프트들을 몇 개 만들어줘."

- AI 도움 내용:
  - 일정 생성 시스템을 Planner, Evaluator, Optimizer 에이전트 구조로 나누는 방향을 제안받았다.

- 관련 코드:
  - `src/planner.py`
    - 사용자 요청을 바탕으로 초기 JSON 일정 생성
  - `src/evaluator.py`
    - 생성된 일정의 문제점과 점수 평가
  - `src/optimizer.py`
    - Evaluator 피드백을 반영해 일정 개선

---

## 2. Planner 프롬프트 개선

- 사용 프롬프트:
  - "planner 프롬프트야"
  - "조건: 현실적인 일정으로 작성 ... markdown code block 금지"

- AI 도움 내용:
  - Planner가 단순 산책/식사 위주의 일정을 만들지 않도록 조건을 구체화했다.
  - 핵심 활동, 휴식, 이동 동선, JSON 출력 조건을 명확히 했다.

- 관련 코드:
  - `src/planner.py`
    - `SYSTEM_PROMPT` 또는 Planner용 프롬프트 문자열 수정
    - 출력 형식을 JSON으로 강제

---

## 3. Evaluator 프롬프트 개선

- 사용 프롬프트:
  - "evaluator 프롬프트야"
  - "같은 피드백을 반복하지 말 것"
  - "이미 개선된 항목은 다시 문제로 지적하지 말 것"

- AI 도움 내용:
  - Evaluator가 같은 문제를 반복 지적하지 않도록 프롬프트를 수정했다.
  - 계획이 충분히 좋으면 억지로 문제를 만들지 않도록 했다.

- 관련 코드:
  - `src/evaluator.py`
    - 평가 기준 프롬프트 수정
    - `issues`가 비어 있을 때 좋은 계획으로 판단하도록 처리

---

## 4. Optimizer 프롬프트 개선

- 사용 프롬프트:
  - "optimizer 프롬프트야"
  - "단순히 표현만 바꾸지 말 것"
  - "필요한 경우 일부 활동을 삭제하거나 새로운 활동을 추가하여 구조를 재구성해도 된다."

- AI 도움 내용:
  - Optimizer가 단순 문장 수정이 아니라 일정 수, 휴식, 이동 거리, 구체성 중 최소 하나를 실제로 개선하도록 했다.

- 관련 코드:
  - `src/optimizer.py`
    - Optimizer 프롬프트 수정
    - Evaluator의 `issues`를 반영하여 새 JSON 계획 생성

---

## 5. Iteration 종료 조건 개선

- 사용 프롬프트:
  - "main.py 이렇게 생겼어. score 어느 부분을 바꾸면 되지?"
  - "한 번에 100 나오면 토론도 안 하고 끝나는 거잖아."

- AI 도움 내용:
  - `min_iterations`를 유지하면서도 일정 횟수 이상 토론 후 종료되도록 구조를 점검했다.
  - 점수가 높더라도 최소 반복 횟수 전에는 바로 종료하지 않도록 했다.

- 관련 코드:
  - `src/main.py`
    - `min_iterations = 4`
    - `max_iterations = 8`
    - `score >= 95`일 때 종료
    - `same_score`, `same_issues`, `same_plan`으로 수렴 여부 판단

---

## 6. Agent 대화 출력 개선

- 사용 프롬프트:
  - "Iteration 4까지는 좋은 점수가 나와도 최고의 계획을 위해서 계속 회의 한다는 식으로 멘트를 했으면 좋겠어."

- AI 도움 내용:
  - 최소 반복 횟수 전에는 좋은 점수가 나와도 추가 논의를 이어간다는 메시지를 붙이는 방식을 제안받았다.

- 관련 코드:
  - `src/main.py`
    - `speak_evaluator(score, issues, plan)` 결과에 iteration 조건별 안내 문구 추가 가능
  - `src/agent_speaker.py`
    - Planner, Evaluator, Optimizer의 자연어 발화 생성

---

## 7. LLM 호출 방식 확인

- 사용 프롬프트:
  - "이거 LLM 어떤 거 써??"
  - "MODEL = os.getenv(\"OPENAI_MODEL\", \"openrouter/auto\") 그럼 이건 무슨 뜻이야?"

- AI 도움 내용:
  - 프로젝트가 OpenRouter API를 통해 LLM을 호출하며, `.env`의 `OPENAI_MODEL` 값이 없으면 `openrouter/auto`를 사용한다는 점을 확인했다.

- 관련 코드:
  - `src/llm_client.py`
    - `OpenAI(api_key=API_KEY, base_url="https://openrouter.ai/api/v1")`
    - `MODEL = os.getenv("OPENAI_MODEL", "openrouter/auto")`
    - `client.chat.completions.create(...)`

---

## 8. Docker 실행 확인

- 사용 프롬프트:
  - Docker 실행 중 터미널 로그를 공유하며 결과를 검토했다.

- AI 도움 내용:
  - Docker 환경에서 실행한 결과를 바탕으로 iteration 흐름, 최종 일정 품질, 종료 조건이 적절한지 확인했다.

- 관련 코드:
  - `Dockerfile`
  - `.env`
  - `requirements.txt`
  - 실행 명령:
    - `docker run -it --env-file .env planloop`