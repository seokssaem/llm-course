"""Day35~38: 검색 베이스라인 → 평가. 키 없이 실행."""
import sys
from core import answer, load_json, retrieve

def evaluate():
    rows = load_json("eval.json")
    hits = 0
    for q, expected in rows:
        predicted = answer(q)["source_id"]
        hits += predicted == expected
        print(f"{'PASS' if predicted == expected else 'FAIL'} | {q} → {predicted or '보류'}")
    return hits, len(rows)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = " ".join(sys.argv[1:])
        print([(s, d["id"]) for s, d in retrieve(q)])
        print(answer(q))
    else:
        correct, total = evaluate()
        print(f"출처 일치 및 답변 보류 정확도: {correct}/{total}")
        print("수업용 개발셋 점수입니다. 별도 평가셋 또는 실제 정확도가 아닙니다.")
