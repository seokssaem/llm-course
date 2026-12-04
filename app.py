"""1단계 완성 앱(Day08 미니 프로젝트 ① 강사 완성본)
실행: uv run streamlit run app.py
흐름: CSV → 정제·집계(코드) → 차트 → 코멘트(규칙 또는 LLM) → 숫자 검증 → 사람 확인 → 리포트 저장
"""
import json

import pandas as pd
import streamlit as st

from core import (DATA, Receipt, local_comment, llm_comment, rejected_detail,
                  summarize_csv, verify_numbers)

st.set_page_config(page_title="AI 판매 리포트", page_icon="📊", layout="centered")
st.title("AI 판매 리포트")
st.info("교육용 가상 자료만 사용하세요. 실제 고객·회사 정보와 API 키는 입력하지 않습니다.")
tab1, tab2 = st.tabs(["판매 리포트", "영수증 → JSON"])

with tab1:
    file = st.file_uploader("교육용 주문 CSV (선택, 최대 256 KiB)", type=["csv"])
    use_api = st.toggle("LLM으로 코멘트 초안 만들기 (과금, 집계값만 전송)", value=False)
    if st.button("리포트 생성", type="primary"):
        data = file.getvalue() if file else (DATA / "orders.csv").read_bytes()
        try:
            stats = summarize_csv(data)
        except (ValueError, UnicodeError) as exc:
            st.error(f"CSV를 확인하세요: {exc}")
            st.stop()
        c1, c2, c3 = st.columns(3)
        c1.metric("총 매출", f"{stats.sales_total:,}원")
        c2.metric("유효 행", stats.valid_rows)
        c3.metric("제외 행", stats.rejected_rows)
        if stats.by_product:
            st.bar_chart(pd.Series(stats.by_product, name="매출(원)"))
        rejected = rejected_detail(data)
        if rejected:
            with st.expander(f"제외된 {len(rejected)}행과 사유"):
                st.dataframe(pd.DataFrame(rejected), hide_index=True)

        comment, source = local_comment(stats), "규칙 기반(무과금)"
        if use_api and stats.valid_rows:
            try:
                comment, source = llm_comment(stats), "LLM 초안"
            except Exception as exc:
                st.warning(f"API 응답을 받지 못해 규칙 기반 코멘트를 표시합니다. ({type(exc).__name__})")
        st.subheader("코멘트")
        st.caption(f"출처: {source}")
        st.json(comment.model_dump())
        unknown = verify_numbers(" ".join(comment.model_dump().values()), stats)
        if unknown:
            st.error(f"집계에 없는 숫자 {unknown} — 이 코멘트는 그대로 쓰지 마세요.")
        else:
            st.success("코멘트의 숫자가 모두 집계값과 일치합니다. 문장의 의미는 사람이 확인하세요.")
        report = {"stats": stats.model_dump(), "comment": comment.model_dump(), "comment_source": source,
                  "unknown_numbers": unknown, "rejected": rejected}
        st.download_button("리포트 JSON 내려받기", json.dumps(report, ensure_ascii=False, indent=2),
                           file_name="sales_report.json", mime="application/json")

with tab2:
    st.write("가상 영수증 이미지에서 상호·수량·합계를 추출합니다. 읽을 수 없는 칸은 null 이 정답입니다.")
    sample = st.selectbox("샘플 영수증", ["R01.png", "R02.png", "R03.png"])
    st.image(str(DATA / "receipts" / sample), width=260)
    live = st.toggle("실제 VLM 호출 (과금)", value=False, key="vlm")
    if st.button("JSON 추출"):
        if live:
            from day07.practice import read_live  # 루트(app.py 폴더)가 경로에 있으므로 패키지처럼 불러온다
            try:
                result = read_live(DATA / "receipts" / sample)
            except Exception as exc:
                st.error(f"VLM 호출 실패({type(exc).__name__}). 키·모델·한도를 확인하세요.")
                st.stop()
        else:
            mock = json.loads((DATA / "receipts" / "mock_responses.json").read_text(encoding="utf-8"))
            result = Receipt.model_validate(mock[sample])
            st.caption("모의 응답 재생 — 실제 OCR 결과가 아닙니다.")
        st.json(result.model_dump())
