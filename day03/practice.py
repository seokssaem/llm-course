"""Day03 Pandas(1) — 잘못된 4행을 버리되 이유를 남기기
실행: uv run day03/practice.py
원칙: 원본(raw)은 절대 바꾸지 않는다. 사본(df)에 '제외사유' 열을 만들어 기록한다.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# 1) 원본은 모두 문자열로 읽는다 → 판다스가 멋대로 형을 바꾸지 않게
raw = pd.read_csv(ROOT / "data" / "orders.csv", dtype=str)
print("원본 10행\n", raw, "\n")

df = raw.copy()
df["제외사유"] = ""

# TODO 1 형변환: 날짜는 pd.to_datetime, 수량·단가는 pd.to_numeric 으로 바꾸세요.
#        변환 실패는 NaN/NaT 가 되도록 errors="coerce" 를 씁니다.
df["date_ok"] = None       # ← pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
df["qty"] = None           # ← pd.to_numeric(...)
df["price"] = None         # ← pd.to_numeric(...)

# TODO 2 사유 기록: 아래 순서대로, 아직 사유가 비어 있는 행에만 기록합니다.
#   ① 날짜 변환 실패 → "날짜 오류"   ② 수량 또는 단가가 NaN → "수량·단가 누락"
#   ③ 수량 또는 단가가 0 이하 → "범위 오류"
#   ④ date,product,quantity,unit_price 가 앞 행과 완전히 같음 → "중복"  (힌트: df.duplicated(subset=[...]))
#   예시) df.loc[df["date_ok"].isna() & (df["제외사유"] == ""), "제외사유"] = "날짜 오류"


# TODO 3 나누기: 사유가 빈 행은 valid, 나머지는 rejected
valid = df.iloc[0:0]        # ← df[df["제외사유"] == ""]
rejected = df.iloc[0:0]     # ← df[df["제외사유"] != ""]

# ---------------- 확인 ----------------
print("제외 사유 집계\n", rejected["제외사유"].value_counts(), "\n")
print(f"유효 {len(valid)}행 / 제외 {len(rejected)}행  (기준: 유효 6 / 제외 4, 사유별 1건씩)")
raw_after = pd.read_csv(ROOT / "data" / "orders.csv", dtype=str)
print("원본 보존:", "✔" if raw.equals(raw_after) else "✘")
if len(valid) == 6:
    valid = valid.astype({"qty": int, "price": int})  # NaN 이 빠졌으니 정수로 확정
    valid[["date", "product", "qty", "price"]].to_csv(OUT / "orders_clean.csv", index=False, encoding="utf-8-sig")
    rejected[["date", "product", "quantity", "unit_price", "제외사유"]].to_csv(
        OUT / "orders_rejected.csv", index=False, encoding="utf-8-sig")
    print("저장: outputs/orders_clean.csv, outputs/orders_rejected.csv  (엑셀에서 열어 원본과 대조)")
