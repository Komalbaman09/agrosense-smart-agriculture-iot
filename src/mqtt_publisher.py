
import json
import time
import ssl
import pandas as pd
import paho.mqtt.client as mqtt

# AWS IoT Core configuration
ENDPOINT = "avtkofhav12tx-ats.iot.eu-north-1.amazonaws.com"
PORT = 8883
TOPIC = "agrosense/sensors/data"

# Certificate paths
CERT_PATH = "config/certs/device.pem.crt"
KEY_PATH = "config/certs/private.pem.key"
CA_PATH = "config/certs/AmazonRootCA1.pem"

# Load simulated sensor data
df = pd.read_csv("data/iot_sensor_data.csv")

# Create MQTT client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="AgroSenseDevice01",
    protocol=mqtt.MQTTv311
)

# Configure mutual TLS authentication
client.tls_set(
    ca_certs=CA_PATH,
    certfile=CERT_PATH,
    keyfile=KEY_PATH,
    tls_version=ssl.PROTOCOL_TLS_CLIENT
)

print("Connecting to AWS IoT Core...")

try:
    client.connect(ENDPOINT, PORT, keepalive=60)
    client.loop_start()

    time.sleep(2)

    for _, row in df.iterrows():
        message = row.to_dict()

        # Convert pandas timestamps to strings
        message["timestamp"] = str(message["timestamp"])

        payload = json.dumps(message)

        result = client.publish(TOPIC, payload, qos=1)
        result.wait_for_publish()

        print(f"Published: {payload}")
        time.sleep(1)

    client.loop_stop()
    client.disconnect()

    print("\nSensor data publishing completed!")

except Exception as error:
    print(f"MQTT connection error: {error}")

