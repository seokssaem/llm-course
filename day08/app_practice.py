"""Day08 미니 프로젝트 ① — 데이터 + LLM 요약 Streamlit 앱
실행: uv run streamlit run day08/app_practice.py
Day05 앱을 바탕으로 아래 TODO를 채워 '검토 가능한 판매 리포트 앱'을 완성합니다.
완성 예시는 루트의 app.py (uv run streamlit run app.py) 입니다.
"""
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core import DATA, local_comment, llm_comment, rejected_detail, summarize_csv, verify_numbers  # noqa: E402,F401

st.title("나의 판매 리포트 앱")   # TODO 0 앱 이름과 설명 문구를 바꾸세요.

file = st.file_uploader("교육용 주문 CSV", type=["csv"])
use_api = st.toggle("LLM 코멘트 (과금)", value=False)

if st.button("리포트 생성"):
    data = file.getvalue() if file else (DATA / "orders.csv").read_bytes()
    try:
        stats = summarize_csv(data)
    except (ValueError, UnicodeError) as exc:
        st.error(f"CSV를 확인하세요: {exc}")
        st.stop()
    st.metric("총 매출", f"{stats.sales_total:,}원")
    if stats.by_product:
        st.bar_chart(pd.Series(stats.by_product))

    # TODO 1 제외 행과 사유를 st.expander 안에 표로 보여 주세요.   → rejected_detail(data)
    # TODO 2 코멘트: 기본은 local_comment, use_api 가 켜져 있으면 llm_comment. 실패하면 경고 후 local 로 대체
    # TODO 3 verify_numbers 로 코멘트의 숫자를 검사해 st.success / st.error 로 표시
    # TODO 4 리포트(JSON)를 st.download_button 으로 내려받게 하세요.
    # TODO 5 아래 3가지 입력으로 앱이 멈추지 않는지 확인하고 스크린샷을 남기세요.
    #        data/orders.csv(정상) / data/orders_wrong_header.csv(열 오류) / data/orders_no_valid.csv(유효 0행)
