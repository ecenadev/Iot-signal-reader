import paho.mqtt.client as mqtt
import random
import time
import json
import os

broker = os.getenv("MQTT_BROKER", "mqtt")
topic = "sensors/energy"

client = mqtt.Client()
client.connect(broker)

sensor_count = 5  # Number of sensors to simulate

while True:
    for sensor_id in range(1, sensor_count + 1):
        data = {
            "timestamp": int(time.time()),
            "device_id": f"simulated_{sensor_id:02d}",  # Unique ID for each sensor
            "voltage": round(random.uniform(3.0, 3.3), 2),
            "current": round(random.uniform(0.1, 0.5), 2)
        }
        client.publish(topic, json.dumps(data))
        print(f"Published data from sensor {sensor_id}")
    time.sleep(2)  # Simulate sending data every 2 seconds
