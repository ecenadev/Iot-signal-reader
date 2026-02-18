import paho.mqtt.client as mqtt
import json
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
import time
import signal
import sys

# Global stop flag
running = True

# MQTT config
broker = os.getenv("MQTT_BROKER", "mqtt")
port = int(os.getenv("MQTT_PORT", 1883))
topic = "sensors/energy"

# TimescaleDB config
def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("TSDB_HOST", "timescaledb"),
        database=os.getenv("TSDB_NAME", "iotdb"),
        user=os.getenv("TSDB_USER", "iotuser"),
        password=os.getenv("TSDB_PASSWORD", "iotpassword"),
        cursor_factory=RealDictCursor
    )

# Function to save data to TimescaleDB
def save_reading(device_id, voltage, current):
    try:
        conn = get_db_connection()
        value = voltage * current
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO sensor_readings (time, device_id, voltage, current, value) VALUES (%s, %s, %s, %s, %s)",
                (datetime.utcnow(), device_id, voltage, current, value)
            )
            conn.commit()
        conn.close()
    except Exception as e:
        print("Database error:", e)

# MQTT callbacks
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to MQTT broker")
        client.subscribe(topic)
    else:
        print(f"❌ Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        save_reading(data["device_id"], data["voltage"], data["current"])
        print("💾 Saved reading:", data)
    except Exception as e:
        print("⚠️ Error processing message:", e)

# Signal handler to exit cleanly
def handle_exit(signum, frame):
    global running
    print("\n🛑 Stopping gracefully...")
    running = False
    client.disconnect()

signal.signal(signal.SIGINT, handle_exit)
signal.signal(signal.SIGTERM, handle_exit)

# MQTT client setup
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Main loop
def main():
    global running
    try:
        client.connect(broker, port)
        client.loop_start()

        print("📡 Waiting for MQTT messages...")
        while running:
            time.sleep(1)

        client.loop_stop()
        print("✅ Clean shutdown complete.")

    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
