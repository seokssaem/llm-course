"""Day04 Pandas(2)+시각화 — 차트보다 먼저 집계가 맞는지 확인하기
실행: uv run day04/practice.py   (먼저 day03 을 끝내 outputs/orders_clean.csv 가 있어야 함)
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core import DATA, summarize_csv  # noqa: E402


def set_korean_font():
    """Windows=맑은 고딕, macOS=AppleGothic, 리눅스/Colab=나눔고딕(설치 필요)."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    names = {f.name for f in font_manager.fontManager.ttflist}
    for name in ["Malgun Gothic", "AppleGothic", "NanumGothic", "WenQuanYi Zen Hei"]:
        if name in names:
            plt.rcParams["font.family"] = name
            plt.rcParams["axes.unicode_minus"] = False
            return name
    return None


clean_path = ROOT / "outputs" / "orders_clean.csv"
if not clean_path.exists():
    raise SystemExit("outputs/orders_clean.csv 가 없습니다. day03 을 먼저 실행하세요. (복구: uv run solutions/day03.py)")
df = pd.read_csv(clean_path)

# TODO 1 매출 열 만들기: sales = qty × price
df["sales"] = 0  # ← df["qty"] * df["price"]

# TODO 2 상품별 매출 합계와 판매 수량 합계를 한 표로 만드세요. 매출 내림차순 정렬
#   힌트: df.groupby("product").agg(매출=("sales", "sum"), 수량=("qty", "sum")).sort_values("매출", ascending=False)
summary = pd.DataFrame({"매출": [], "수량": []})

print(summary, "\n")

# ---------------- 검산: 판다스 결과 = 순수 파이썬(core.py) 결과 ----------------
expected = summarize_csv((DATA / "orders.csv").read_bytes())
ok = (int(summary["매출"].sum()) == expected.sales_total and
      {k: int(v) for k, v in summary["매출"].items()} == expected.by_product)
print("검산:", "✔ 두 방법의 합계가 같습니다" if ok else "✘ 합계가 다릅니다 → TODO 1·2 확인")
if len(summary):
    print("매출 1위:", summary["매출"].idxmax(), "/ 수량 1위:", summary["수량"].idxmax(), "← 같은가요?")

# TODO 3 차트: 상품별 매출 막대 차트를 그려 outputs/day04_sales.png 로 저장하세요.
#   축 제목에 단위(원)를 넣습니다. 한글이 깨지면 맨 위에 정의된 set_korean_font() 를 먼저 호출합니다.
#   힌트: import matplotlib.pyplot as plt → set_korean_font() → summary["매출"].plot.bar(...) → plt.savefig(...)
