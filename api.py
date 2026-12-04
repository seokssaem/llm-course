"""Day45~48: FastAPI 로컬 서버. Swagger: /docs"""
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from core import answer

app = FastAPI(title="교육용 쇼핑몰 FAQ API")

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=400)

    @field_validator("question")
    @classmethod
    def not_blank(cls, value):
        if not value.strip():
            raise ValueError("빈 질문은 사용할 수 없습니다.")
        return value.strip()

class Answer(BaseModel):
    answer: str
    source_id: str | None
    title: str | None

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/rag/query", response_model=Answer)
def query(body: Question):
    return answer(body.question)

@app.post("/chat", response_model=Answer)
def chat(body: Question):
    return answer(body.question)
