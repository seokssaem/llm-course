"""Day35~37: 외부 패키지 없이 문자 2-gram 벡터와 코사인 유사도 관찰.
상용 임베딩이나 벡터DB 예제는 아니며, 검색 원리를 보여주는 작은 비교 실습입니다.
"""
import re
import sys
from collections import Counter
from math import sqrt
from core import load_json, answer

def vector(text: str) -> Counter:
    text = re.sub(r"[^\w]", "", text.casefold()).replace("_", "")
    return Counter(text[i:i+2] for i in range(len(text)-1))

def cosine(a: Counter, b: Counter) -> float:
    denominator = sqrt(sum(x*x for x in a.values()) * sum(x*x for x in b.values()))
    return sum(x*b[k] for k, x in a.items()) / denominator if denominator else 0.0

def ranking(q):
    query = vector(q)
    scores = [(cosine(query, vector(f"{d['title']} {' '.join(d['terms'])} {d['answer']}")), d["id"])
              for d in load_json("kb.json")]
    return sorted(scores, reverse=True)

if __name__ == "__main__":
    qs = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else [q for q,_ in load_json("eval.json")]
    for q in qs:
        ranked = ranking(q)
        predicted = ranked[0][1] if ranked[0][0] >= .10 else "보류"
        print(f"{q}\n키워드: {answer(q)['source_id'] or '보류'} | 2-gram: {predicted} | 순위: {[(i,round(s,3)) for s,i in ranked]}")
