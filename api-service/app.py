from flask import Flask, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def get_db():
    return psycopg2.connect(
        host="timescaledb",
        database="iotdb",
        user="iotuser",
        password="iotpassword",
        cursor_factory=RealDictCursor
    )

@app.route('/api/energy')
def get_energy():
    try:
        with get_db() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                  SELECT 
                        time, 
                        voltage,
                        current,
                            device_id
                    FROM sensor_readings
                    ORDER BY time DESC
                    LIMIT 100  
                """)
                rows = cur.fetchall()
                results = [{'device_id':row['device_id'],'hour': str(row['time']), 'avg_value': row['voltage'],'current':row['current']} for row in rows]
                return jsonify(results)
    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"error": str(e)}), 500


@app.route('/api/health')
def health_check():
    try:
        with get_db() as conn:
            return jsonify({"status": "healthy"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500