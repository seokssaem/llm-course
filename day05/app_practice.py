"""Day05 Streamlit 첫 앱
실행: uv run streamlit run day05/app_practice.py
TODO 1~5를 하나씩 풀고 저장(Ctrl+S)하면 브라우저가 다시 실행됩니다.
핵심 개념: 위젯을 건드릴 때마다 '스크립트 전체가 위에서부터 다시 실행'된다.
"""
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core import DATA, summarize_csv  # noqa: E402

st.title("우리의 첫 판매 대시보드")
st.caption("교육용 가상 데이터만 올립니다.")

# TODO 5 [상태 관리] 버튼을 누른 횟수를 st.session_state 로 세어 사이드바에 표시하세요.
#   힌트: if "runs" not in st.session_state: st.session_state.runs = 0

uploaded = st.file_uploader("교육용 주문 CSV (없으면 샘플 사용)", type=["csv"])

# TODO 1 [미리보기] 업로드한 파일이 있으면 st.dataframe 으로 원본을 보여 주세요.
#   힌트: pd.read_csv(uploaded, dtype=str)  ※ 읽은 뒤에는 uploaded.seek(0) 으로 되감기

if st.button("매출 집계"):
    data = uploaded.getvalue() if uploaded else (DATA / "orders.csv").read_bytes()
    try:
        stats = summarize_csv(data)
    except (ValueError, UnicodeError) as exc:
        st.error(f"CSV를 확인하세요: {exc}")
        st.stop()
    st.metric("총 매출(원)", stats.sales_total)
    # TODO 2 [레이아웃] st.columns(3) 로 총 매출 / 유효 행 / 제외 행을 나란히 보여 주세요. (위 metric 은 지워도 됨)
    # TODO 3 [차트] stats.by_product 로 막대 차트를 그리세요. 힌트: st.bar_chart(pd.Series(stats.by_product))
    # TODO 4 [표] 상품별 매출과 수량(stats.qty_by_product)을 한 표로 보여 주세요.
