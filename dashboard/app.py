from flask import Flask, render_template
import boto3
import pandas as pd
import json
from decimal import Decimal

app = Flask(__name__)

dynamodb = boto3.resource("dynamodb", region_name="eu-north-1")
table = dynamodb.Table("agrosense-sensor-data")


@app.route("/")
def dashboard():
    response = table.scan()
    items = response.get("Items", [])

    for item in items:
        for key, value in item.items():
            if isinstance(value, Decimal):
                item[key] = float(value)

    items.sort(key=lambda x: x["timestamp"], reverse=True)

    total_records = len(items)

    avg_temperature = round(
        sum(item["temperature"] for item in items) / total_records, 2
    ) if total_records else 0

    avg_moisture = round(
        sum(item["soil_moisture"] for item in items) / total_records, 2
    ) if total_records else 0

    avg_humidity = round(
        sum(item["humidity"] for item in items) / total_records, 2
    ) if total_records else 0

    with open("data/cloud_monitoring_logs.json") as file:
        logs = json.load(file)

    connected = sum(1 for log in logs if log["connected"])
    disconnected = sum(1 for log in logs if not log["connected"])

    avg_latency = round(
        sum(log["latency_ms"] for log in logs) / len(logs), 2
    ) if logs else 0

    return render_template(
        "index.html",
        data=items,
        total_records=total_records,
        avg_temperature=avg_temperature,
        avg_moisture=avg_moisture,
        avg_humidity=avg_humidity,
        connected=connected,
        disconnected=disconnected,
        avg_latency=avg_latency
    )


if __name__ == "__main__":
    app.run(debug=True)
