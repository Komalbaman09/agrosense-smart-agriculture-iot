import json
import boto3
import os
from decimal import Decimal
from datetime import datetime, timezone

dynamodb = boto3.resource("dynamodb")

TABLE_NAME = os.environ.get("TABLE_NAME", "agrosense-sensor-data")
table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    try:
        print("Received sensor data:", json.dumps(event))

        item = {
            "device_id": event["device_id"],
            "timestamp": str(event.get(
                "timestamp",
                datetime.now(timezone.utc).isoformat()
            )),
            "farm_id": event.get("farm_id", "Unknown"),
            "temperature": Decimal(str(event["temperature"])),
            "soil_moisture": Decimal(str(event["soil_moisture"])),
            "humidity": Decimal(str(event["humidity"]))
        }

        table.put_item(Item=item)

        print("Sensor record stored successfully:", item)

        return {
            "statusCode": 200,
            "body": json.dumps("Sensor data stored successfully")
        }

    except Exception as error:
        print("Error processing sensor data:", str(error))
        raise
