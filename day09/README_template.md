# (앱 이름) — 판매 리포트 앱

> 한 줄 소개: 가상 주문 CSV를 올리면 매출을 집계하고, 숫자가 검증된 코멘트를 보여 주는 Streamlit 앱입니다.

![실행 화면](screenshot.png)

## 실행 방법
[uv](https://docs.astral.sh/uv/) 가 필요합니다.
```bash
uv sync
uv run streamlit run app.py
```
uv 가 없으면: `python -m venv .venv` → `.venv\Scripts\python.exe -m pip install -r requirements.txt` → `.venv\Scripts\python.exe -m streamlit run app.py`

## 무엇을 하나요
| 단계 | 누가 | 내용 |
|---|---|---|
| 정제·집계 | 코드 | 잘못된 행을 사유와 함께 제외하고 상품별 매출을 계산 |
| 코멘트 | LLM 또는 규칙 | 집계 JSON만 받아 3줄 코멘트 작성 |
| 검증 | 코드 + 사람 | 코멘트 속 숫자가 집계에 있는지 검사, 의미는 사람이 확인 |

## 확인한 입력 (테스트)
| 입력 | 기대 결과 | 실제 결과 |
|---|---|---|
| data/orders.csv | 83,000원, 유효 6 / 제외 4 | |
| data/orders_wrong_header.csv | 열 이름 오류 안내, 앱 유지 | |
| data/orders_no_valid.csv | "유효 거래 없음" | |

## 한계와 다음 개선
- 예) 중복 판단을 행 전체 일치로만 한다. 실제 업무에서는 주문 ID가 필요하다.
- 예) LLM 코멘트의 '의미'는 자동으로 검증하지 못한다.

## 데이터와 비밀키
- 모든 데이터는 교육용 가상 데이터입니다.
- API 키는 `.env`에만 두며 저장소에 올리지 않았습니다(`.gitignore` 확인).
