# AgroSense Smart Agriculture IoT Cloud Architecture

## Architecture Diagram

```mermaid
flowchart TD
    A[Farm Sensors AS-101 to AS-105] --> B[Python Sensor Simulator]
    B --> C[MQTT over TLS]
    C --> D[AWS IoT Core]
    D --> E[AWS IoT Rule]
    E --> F[AWS Lambda Sensor Processor]
    F --> G[Amazon DynamoDB]
    F --> H[Amazon CloudWatch Logs]
    G --> I[Flask Web Dashboard]
    I --> J[Temperature and Soil Moisture Charts]
    I --> K[Connectivity and Latency Monitoring]
