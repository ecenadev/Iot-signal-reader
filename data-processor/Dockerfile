FROM python:3.9-slim

WORKDIR /app

# Install dependencies directly (no requirements.txt needed)
RUN pip install paho-mqtt psycopg2-binary

COPY energy_processor.py .

CMD ["python", "energy_processor.py"]