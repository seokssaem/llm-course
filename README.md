# LLM 인공지능 서비스 개발 · 실습팩 (1단계 Day01~09)

가상 쇼핑몰 주문 10행에서 출발합니다. **숫자는 코드가 계산하고, 문장은 LLM이 쓰고, 확인은 사람이 합니다.**
기본 실습은 API 키와 GPU 없이 돌아갑니다. 실제 고객·회사·수강생 정보는 넣지 않습니다.

## 1. 처음 한 번: 설치 (uv)

패키지 관리는 **uv** 로 합니다. 파이썬 3.11 설치, 가상환경(`.venv`), 패키지 설치를 uv 가 한 번에 처리합니다.

**① uv 설치** (컴퓨터당 한 번)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

- 설치 후 **터미널을 닫았다 다시 열고** `uv --version` 으로 확인합니다.
- 회사 PC 보안 정책으로 위 명령이 막히면: `winget install --id=astral-sh.uv -e`, 그래도 안 되면 아래 「uv 를 못 쓸 때」로 갑니다.
- macOS/리눅스: `curl -LsSf https://astral.sh/uv/install.sh | sh`

**② 실습 폴더 준비** — ZIP을 풀고 `llm-course` 폴더를 VS Code에서 연 뒤 터미널(Ctrl+`)에서:

```powershell
uv sync
uv run day01/check_env.py
```

- `uv sync` 는 `pyproject.toml`·`uv.lock` 대로 `.venv` 를 만들고, 파이썬 3.11 이 없으면 자동으로 내려받습니다. 강사 PC와 같은 버전이 설치됩니다.
- 실행은 항상 `uv run 파일.py` 입니다. 가상환경을 켜거나(activate) 경로를 길게 칠 필요가 없습니다.
- VS Code 오른쪽 아래 인터프리터는 `.venv` 를 고릅니다(코드 자동완성·빨간 줄 표시용).
- 사용자 폴더 이름이 한글이면 실습 폴더는 `C:\study\llm-course` 처럼 영문 경로에 둡니다.
- 패키지를 더 쓰고 싶을 때(캡스톤 등): `uv add 패키지이름` → `pyproject.toml` 과 `uv.lock` 에 자동 기록됩니다.

**uv 를 못 쓸 때** (pip 대안, `requirements.txt` 는 `uv.lock` 과 같은 버전)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe day01/check_env.py
```

이 경우 아래 표의 `uv run` 을 `.\.venv\Scripts\python.exe` 로, `uv run streamlit` 을 `.\.venv\Scripts\python.exe -m streamlit` 으로 바꿔 실행합니다. 설치 자체가 막히면 `notebooks/` 의 Colab 노트북으로 같은 실습을 합니다.

## 2. 차시별 실행표

| Day | 실습 파일 | 실행 | 기준 출력 |
|---|---|---|---|
| 01 | `day01/check_env.py` | `uv run day01/check_env.py` | 유효 6행 / 제외 4행 / 83,000원 ✔ |
| 02 | `day02/practice.py` | `uv run day02/practice.py` | TODO 5개 → `5/5 통과` |
| 03 | `day03/practice.py` | `uv run day03/practice.py` | 유효 6 / 제외 4, 사유별 1건, 원본 보존 ✔ |
| 04 | `day04/practice.py` | `uv run day04/practice.py` | 텀블러 45,000 / 노트 20,000 / 펜 18,000, 검산 ✔ |
| 05 | `day05/app_practice.py` | `uv run streamlit run day05/app_practice.py` | 지표 3개·막대 차트·표·버튼 횟수 |
| 06 | `day06/practice.py` | `uv run day06/practice.py` | 모의 응답 B에서 `['20', '52,000']` 반려 |
| 07 | `day07/practice.py` | `uv run day07/practice.py` | 필드 정확도 7/9, 오류 2건 분류 |
| 08 | `day08/app_practice.py` | `uv run streamlit run day08/app_practice.py` | 정상·열 오류·유효 0행 입력에서 앱이 멈추지 않음 |
| 09 | `day09/` | README 템플릿, Git 명령 모음 | GitHub 저장소 링크 + 90초 발표 |

완성 앱 예시: `uv run streamlit run app.py` (판매 리포트 + 영수증 JSON 탭)

Colab: `notebooks/day03_04_pandas_colab.ipynb`, `notebooks/day06_07_llm_api_colab.ipynb` 를 Colab에서 엽니다(파일 → 노트 업로드).

## 3. 실제 API는 강사 안내가 있을 때만

1. `.env.example` 을 복사해 `.env` 를 만들고 키와 모델 ID를 넣습니다. 모델 ID는 강사가 공지합니다.
2. `uv run day06/practice.py --live`, `uv run day07/practice.py --live`, 또는 앱의 토글로만 호출합니다.
3. 구조화 출력은 **형식**을 보장할 뿐 **사실**을 보장하지 않습니다. 숫자는 집계값과 대조합니다.
4. 401 = 키, 404 = 모델 ID·권한, 429 = 호출 한도·크레딧. 수업 중에는 재시도하지 말고 모의 모드로 계속합니다.
5. `.env` 는 Git에 올리지 않습니다(`.gitignore` 에 이미 들어 있음). 키를 올렸다면 즉시 폐기·재발급합니다.

## 4. 결석했을 때

1. 위 표에서 빠진 Day의 실행 명령으로 **기준 출력**을 먼저 재현합니다.
2. 강사가 공개한 `solutions/` 의 같은 Day 파일을 실행해 완성 상태를 봅니다.
3. 스타터로 돌아와 TODO 1개 이상을 직접 풀고, 실습지의 「결석 복구」 칸에 기록합니다.

## 5. 폴더 구조

```
llm-course/
├─ core.py            공통 로직(집계·제외 사유·코멘트·숫자 검증·LLM 호출)
├─ app.py             1단계 완성 앱(강사 시연)
├─ day01 … day09/     차시별 실습(스타터, TODO)
├─ data/              가상 주문 CSV 3종, 가상 영수증 3장, 모의 응답
├─ notebooks/         Colab 노트북 2개
├─ tests/             강사용 사전 점검 (uv run python -m unittest discover -s tests -v)
├─ pyproject.toml, uv.lock, .python-version   uv 설정(버전 고정)
├─ requirements.txt   pip 대안용(uv.lock 에서 생성)
├─ api.py, rag_demo.py, vector_demo.py, rag_live.py, tool_demo.py, Dockerfile   4·5단계 미리보기
└─ tools/             강사용: 영수증·노트북 재생성
```

수강생 배포본에는 `solutions/`, `expected/`, `tests/`, `tools/` 가 빠져 있습니다. 해당 차시가 끝나면 강사가 공개합니다.

공식 문서: [uv](https://docs.astral.sh/uv/) · [OpenAI Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) · [Streamlit API](https://docs.streamlit.io/develop/api-reference) · [pandas 사용자 가이드](https://pandas.pydata.org/docs/user_guide/index.html)
