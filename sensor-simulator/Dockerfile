FROM python:3.9-slim
WORKDIR /app
COPY sensor_simulator.py .
RUN pip install paho-mqtt
CMD ["python", "sensor_simulator.py"]