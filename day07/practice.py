"""Day07 Vision-LLM 첫 체험 — 영수증 이미지를 JSON으로
실행: uv run day07/practice.py           ← 무과금 모의 응답(기본, 실제 OCR 아님)
     uv run day07/practice.py --live    ← 실제 VLM 호출 (.env, 이미지 입력 지원 모델)
순서: ① data/receipts 의 R01~R03.png 를 직접 보고 정답을 예측한다
     ② 모델(또는 모의) 결과와 정답표를 필드별로 비교한다
     ③ 틀린 이유를 '못 읽음 / 잘못 읽음 / 지어냄' 중 하나로 분류한다
"""
import argparse
import base64
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core import DATA, Receipt, _openai  # noqa: E402

RECEIPTS = DATA / "receipts"
FIELDS = ["store", "quantity", "total_krw"]
PROMPT = ("교육용 가상 영수증 이미지입니다. 이미지에서 직접 읽히는 값만 추출하세요. "
          "가려지거나 읽을 수 없는 칸은 계산하거나 추측하지 말고 null 로 두세요. 금액은 숫자만 씁니다.")


def read_live(path: Path) -> Receipt:
    client, model = _openai()
    uri = "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")
    r = client.responses.parse(
        model=model, text_format=Receipt, max_output_tokens=600, store=False,
        input=[{"role": "user", "content": [
            {"type": "input_text", "text": PROMPT},
            {"type": "input_image", "image_url": uri, "detail": "high"},
        ]}],
    )
    if r.output_parsed is None:
        raise ValueError("구조화 응답을 받지 못했습니다.")
    return r.output_parsed


def load_answer_key() -> dict:
    with open(RECEIPTS / "answer_key.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    to_int = lambda v: int(v) if v else None  # noqa: E731
    return {r["image"]: {"store": r["store"] or None, "quantity": to_int(r["quantity"]),
                         "total_krw": to_int(r["total_krw"])} for r in rows}


# TODO 1 [비교] 정답(dict)과 예측(dict)을 필드별로 비교해 틀린 필드 목록을 돌려주세요.
#   예) [("total_krw", 45000, 46000)]   ← (필드, 정답, 예측)
def compare(answer: dict, predicted: dict) -> list[tuple]:
    raise NotImplementedError("TODO 1")


# TODO 2 [분류] 틀린 필드 하나를 '못 읽음'(정답 있음, 예측 null) / '지어냄'(정답 null, 예측 있음) / '잘못 읽음' 으로 분류
def error_type(expected, got) -> str:
    raise NotImplementedError("TODO 2")


# TODO 3 [심화] 가상 명함 스키마 BusinessCard(name, company, phone, email) 를 직접 정의해 보세요.
#   실제 사람의 명함·영수증은 올리지 않습니다.


def run(live=False, compare_fn=None, error_fn=None):
    compare_fn, error_fn = compare_fn or compare, error_fn or error_type
    key = load_answer_key()
    mock = json.loads((RECEIPTS / "mock_responses.json").read_text(encoding="utf-8"))
    print("모드:", "실제 VLM 호출" if live else "모의 응답 재생(실제 OCR 아님)", "\n")
    correct = total = 0
    for image, answer in key.items():
        if live:
            try:
                pred = read_live(RECEIPTS / image).model_dump()
            except Exception as exc:
                raise SystemExit(f"VLM 호출 실패({type(exc).__name__}: {exc})\n"
                                 "401=키, 404=모델 ID, 429=한도·크레딧, 400=이미지 입력을 지원하지 않는 모델일 수 있음.\n"
                                 "수업 중에는 모의 모드(--live 없이)로 계속합니다.")
        else:
            pred = Receipt.model_validate(mock[image]).model_dump()
        print(f"{image}  예측={pred}")
        try:
            wrong = compare_fn(answer, pred)
        except NotImplementedError:
            print("   … TODO 1 아직 안 풀었음 — 위 예측과 정답표(answer_key.csv)를 눈으로 비교하세요")
            continue
        correct += len(FIELDS) - len(wrong)
        total += len(FIELDS)
        for field, exp, got in wrong:
            try:
                kind = error_fn(exp, got)
            except NotImplementedError:
                kind = "TODO 2 아직 안 풀었음"
            print(f"   ✘ {field}: 정답 {exp} / 예측 {got} → {kind}")
    if total == 0:
        print("\n필드 정확도: TODO 1 을 풀면 계산됩니다  (모의 응답 기준 정답: 7/9, 오류 2건)")
        return correct, total
    print(f"\n필드 정확도 {correct}/{total}" + ("" if live else "  (모의 응답 기준 정답: 7/9, 오류 2건)"))
    return correct, total


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--live", action="store_true")
    run(p.parse_args().live)
