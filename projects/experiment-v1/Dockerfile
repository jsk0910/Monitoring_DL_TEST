FROM python:3.9-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
CMD ["python", "-u", "src/main.py"] 
# -u 옵션: 로그가 버퍼링 없이 바로 찍히게 함 (실시간 확인용)