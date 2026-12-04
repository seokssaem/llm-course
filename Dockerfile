# 5단계(Day47) 실습용: FAQ API 컨테이너
FROM python:3.11-slim
WORKDIR /course
COPY requirements-api.txt .
RUN pip install --no-cache-dir -r requirements-api.txt && useradd --create-home course
COPY core.py api.py ./
COPY data ./data
USER course
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
