
import csv
import random
import json
import time
from datetime import datetime, timezone

# AgroSense Smart Agriculture Sensor Simulator

FARMS = ["Farm_A", "Farm_B", "Farm_C"]

DEVICE_IDS = [
    "AS-101",
    "AS-102",
    "AS-103",
    "AS-104",
    "AS-105"
]

sensor_data = []
monitoring_logs = []

for i in range(20):
    for device in DEVICE_IDS:

        farm = random.choice(FARMS)

        temperature = round(random.uniform(22, 38), 2)
        soil_moisture = round(random.uniform(20, 80), 2)
        humidity = round(random.uniform(35, 90), 2)

        timestamp = datetime.now(timezone.utc).isoformat()

        # Generate sensor dataset
        record = {
            "timestamp": timestamp,
            "farm_id": farm,
            "device_id": device,
            "temperature": temperature,
            "soil_moisture": soil_moisture,
            "humidity": humidity
        }

        sensor_data.append(record)

        # Simulate cloud connectivity and latency
        connected = random.choice([True, True, True, False])
        latency = round(random.uniform(50, 500), 2)

        log = {
            "timestamp": timestamp,
            "device_id": device,
            "connected": connected,
            "latency_ms": latency,
            "status": "SUCCESS" if connected else "FAILED"
        }

        monitoring_logs.append(log)

# Save sensor data as CSV
with open("data/iot_sensor_data.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=sensor_data[0].keys())
    writer.writeheader()
    writer.writerows(sensor_data)

# Save cloud monitoring data as JSON
with open("data/cloud_monitoring_logs.json", "w") as file:
    json.dump(monitoring_logs, file, indent=4)

print("AgroSense IoT Dataset Generated Successfully!")
print(f"Sensor Records: {len(sensor_data)}")
print(f"Monitoring Records: {len(monitoring_logs)}")
print("CSV: data/iot_sensor_data.csv")
print("JSON: data/cloud_monitoring_logs.json")

