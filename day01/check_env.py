"""Day01 환경 점검. 실행: uv run day01/check_env.py
화면에 나온 4줄을 캡처해 제출합니다. API 키는 필요 없습니다."""
import importlib.util
import os
import platform
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

print("1) 파이썬 버전 :", platform.python_version(), "(3.11 권장)")
print("2) 실행 파일   :", sys.executable, "← .venv 가 들어 있어야 정상")
print("3) 현재 폴더   :", os.getcwd())

missing = [m for m in ["pandas", "pydantic", "PIL", "matplotlib", "streamlit", "openai", "dotenv"]
           if importlib.util.find_spec(m) is None]
if missing:
    print("   설치 안 된 패키지:", ", ".join(missing))
    print("   → uv sync   (uv 를 못 쓰면: python -m pip install -r requirements.txt)")

from core import DATA, summarize_csv  # noqa: E402

stats = summarize_csv((DATA / "orders.csv").read_bytes())
print(f"4) 판매 집계   : 유효 {stats.valid_rows}행 / 제외 {stats.rejected_rows}행 / 총 {stats.sales_total:,}원")
print("기준 출력: 유효 6행 / 제외 4행 / 총 83,000원" + ("  ✔ 일치" if stats.sales_total == 83000 else "  ✘ 강사에게 문의"))
