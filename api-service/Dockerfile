FROM python:3.9-slim
WORKDIR /app

RUN pip install --no-cache-dir flask gunicorn psycopg2-binary flask-cors
COPY . .
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]