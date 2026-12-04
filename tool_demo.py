"""Day39~41: 도구 호출 계약·승인 시뮬레이션. LLM/외부 API/주문 변경 없음."""
import argparse
from typing import Literal
from pydantic import BaseModel
from core import track_order

class OrderArgs(BaseModel):
    order_code: Literal["DEMO-001","DEMO-002"]

def dispatch(name: str, payload: dict, approved: bool) -> dict:
    if name != "track_order":
        return {"status":"허용하지 않는 도구"}
    args = OrderArgs.model_validate(payload)
    if not approved:
        return {"status":"승인 대기"}
    return track_order(args.order_code)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--approve", action="store_true")
    args = p.parse_args()
    print(dispatch("track_order", {"order_code":"DEMO-001"}, args.approve))
