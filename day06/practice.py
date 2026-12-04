"""Day06 LLM API 첫 호출 — 숫자는 코드가, 문장은 LLM이, 확인은 사람이
실행: uv run day06/practice.py            ← 무과금 모의 응답(기본)
     uv run day06/practice.py --live     ← 실제 API (.env 필요, 소액 과금)
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core import DATA, SYSTEM_PROMPT, Comment, Stats, llm_comment, summarize_csv  # noqa: E402

stats = summarize_csv((DATA / "orders.csv").read_bytes())


# TODO 1 [검증 함수] text 속 숫자 중 집계값에 없는 숫자를 리스트로 돌려주세요.
#   힌트: re.findall(r"\d[\d,]*", text) 로 숫자를 찾고 쉼표를 지운 뒤 int 로 바꿉니다.
#        허용할 숫자: 총매출, 유효/제외 행 수, 상품별 매출·수량, 순위(1~상품 수)
def find_unknown_numbers(text: str, stats: Stats) -> list[str]:
    raise NotImplementedError("TODO 1")   # ← 이 줄을 지우고 구현한 뒤 core.verify_numbers 와 비교해 보세요


def review(comment: Comment, label: str, checker):
    text = " ".join(comment.model_dump().values())
    print(f"③ {label}\n{comment.model_dump_json(indent=2)}")
    try:
        unknown = checker(text, stats)
    except NotImplementedError:
        print("   검사: … TODO 1 아직 안 풀었음 (지금은 숫자를 눈으로 확인하세요)\n")
        return
    print("   검사:", "✔ 모든 숫자가 집계값에 있음" if not unknown else f"✘ 집계에 없는 숫자 {unknown} → 반려")
    print("   사람 확인: 숫자 말고 '인과·추천' 문장이 데이터로 뒷받침되나요?\n")


def run(live=False, checker=find_unknown_numbers):
    print("① LLM에 보낼 입력(집계 JSON) — 원본 CSV가 아니라 집계값만 보냅니다")
    print(stats.model_dump_json(indent=2), "\n")
    print("② 시스템 프롬프트\n" + SYSTEM_PROMPT, "\n")
    if live:
        try:
            review(llm_comment(stats), "실제 LLM 응답", checker)
        except Exception as exc:
            raise SystemExit(f"API 호출 실패({type(exc).__name__}: {exc})\n"
                             "401=키, 404=모델 ID, 429=한도·크레딧. 수업 중에는 모의 모드로 계속합니다.")
    else:
        mock = json.loads((DATA / "stats_mock_llm.json").read_text(encoding="utf-8"))
        # Pydantic 이 JSON 구조(필드 3개, 모두 문자열)를 검증합니다. 필드가 빠지면 여기서 오류.
        review(Comment.model_validate(mock["good"]), "모의 응답 A", checker)
        review(Comment.model_validate(mock["bad"]), "모의 응답 B (그럴듯하지만 문제가 있는 응답)", checker)


# TODO 2 [프롬프트 실험] core.SYSTEM_PROMPT 의 규칙 1을 지우고 --live 로 다시 실행해 차이를 기록하세요. (강사 시연 가능)
# TODO 3 [스키마] Comment 에 risk(주의할 점) 필드를 추가한 MyComment 를 만들어 보세요. (심화)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--live", action="store_true", help="실제 API 호출(과금)")
    run(p.parse_args().live)
