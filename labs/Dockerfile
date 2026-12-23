FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY retrieval ./retrieval
COPY mlops ./mlops
COPY stream ./stream
RUN chown -R 10001:10001 /app
USER 10001
CMD ["python","-m","uvicorn","retrieval.app:app","--host","0.0.0.0","--port","8001"]
