"""Day02 파이썬 핵심 — 주문 한 줄을 함수로 만들기
실행: uv run day02/practice.py
TODO 1~5를 순서대로 채웁니다. 푼 만큼 ✔ 가 늘어납니다. 막히면 solutions/day02.py 를 봅니다(강사 공개 후).
"""
import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"

# 정상 주문 6건 (수량, 단가)
ORDERS = [(2, 15000), (3, 4000), (1, 15000), (5, 2000), (2, 4000), (4, 2000)]


# TODO 1 [함수] 수량 × 단가를 돌려주세요.
def line_total(quantity, unit_price):
    raise NotImplementedError("TODO 1")


# TODO 2 [반복] for 문과 line_total 로 ORDERS 전체 합계를 구하세요.
def total(orders):
    raise NotImplementedError("TODO 2")


# TODO 3 [예외 처리] 문자열을 정수로 바꿉니다. 빈 값이나 'abc'처럼 바꿀 수 없으면 None.
#   힌트: try / except ValueError
def to_int(text):
    raise NotImplementedError("TODO 3")


# TODO 4 [조건] CSV 한 행(dict)이 정상인지 판단합니다.
#   정상 조건: 날짜가 YYYY-MM-DD 로 읽힌다 / 수량·단가가 정수이고 0보다 크다
#   힌트: date.fromisoformat(row["date"]) 는 잘못된 날짜에서 ValueError
def is_valid(row):
    raise NotImplementedError("TODO 4")


# TODO 5 [파일 입출력] data/orders.csv 를 읽어 정상 행만 합계를 냅니다.
#   완전히 같은 행이 다시 나오면 한 번만 셉니다. 힌트: seen = set() 에 tuple 저장
def total_from_csv(path):
    raise NotImplementedError("TODO 5")


# ---------------- 아래는 고치지 않습니다 ----------------
def check():
    tests = [
        ("TODO 1", lambda: line_total(2, 15000) == 30000),
        ("TODO 2", lambda: total(ORDERS) == 83000),
        ("TODO 3", lambda: (to_int("15000"), to_int(""), to_int("abc")) == (15000, None, None)),
        ("TODO 4", lambda: is_valid({"date": "2026-11-02", "quantity": "2", "unit_price": "15000"})
                   and not is_valid({"date": "not-a-date", "quantity": "2", "unit_price": "4000"})
                   and not is_valid({"date": "2026-11-05", "quantity": "-2", "unit_price": "2000"})),
        ("TODO 5", lambda: total_from_csv(DATA / "orders.csv") == 83000),
    ]
    done = 0
    for name, test in tests:
        try:
            ok = bool(test())
        except NotImplementedError:
            print(f"… {name} 아직 안 풀었음")
            continue
        except Exception as exc:  # 학생 코드의 오류를 보여 주고 계속 진행
            print(f"✘ {name} 실행 오류: {type(exc).__name__}: {exc}")
            continue
        print(("✔ " if ok else "✘ ") + name + ("" if ok else " 결과가 기대값과 다릅니다"))
        done += ok
    print(f"\n{done}/5 통과" + ("  — 모든 확인 통과! 🎉" if done == 5 else ""))


if __name__ == "__main__":
    check()
