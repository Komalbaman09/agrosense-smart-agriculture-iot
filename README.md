# AgroSense – Smart Agriculture IoT Monitoring System

## Project Overview

AgroSense is a cloud-based Smart Agriculture IoT monitoring prototype designed to collect, process, store, and visualize environmental sensor data from agricultural farms.

The system uses AWS IoT Core for secure MQTT-based ingestion, AWS Lambda for serverless data processing, Amazon DynamoDB for sensor data storage, and a Flask dashboard for monitoring farm conditions.

This project demonstrates cloud architecture, Infrastructure as Code, IoT data ingestion, serverless computing, and basic monitoring.

## Architecture

Farm Sensors → Python Sensor Simulator → MQTT over TLS → AWS IoT Core → AWS IoT Rule → AWS Lambda → Amazon DynamoDB → Flask Dashboard

AWS Lambda also sends execution logs to Amazon CloudWatch.

Architecture documentation is available in `docs/architecture.md`.

## Key Features

- Simulated agricultural sensor data from multiple devices and farms
- MQTT-based sensor data publishing using TLS certificates
- AWS IoT Core device registration and IoT policy
- AWS IoT Rule for automatic message routing
- AWS Lambda serverless processing
- DynamoDB storage for sensor readings
- Flask web dashboard for data visualization
- Temperature, soil moisture, and humidity monitoring
- Sensor connectivity and latency metrics using simulated monitoring logs
- Terraform-based AWS infrastructure provisioning
- CloudWatch logging for Lambda execution monitoring

## AWS Services Used

| Service | Purpose |
|---|---|
| AWS IoT Core | IoT device connectivity and MQTT ingestion |
| AWS IoT Rules | Route incoming sensor messages |
| AWS Lambda | Process and store sensor data |
| Amazon DynamoDB | Store sensor readings |
| Amazon CloudWatch | Monitor Lambda execution logs |
| AWS IAM | Manage permissions and access |
| Terraform | Provision cloud infrastructure |

## Technologies

- Python
- Flask
- MQTT
- Boto3
- Pandas
- AWS
- Terraform
- HTML
- Chart.js
- JSON and CSV

## Project Structure

```text
agro-sense-iot/
├── dashboard/
│   ├── app.py
│   └── templates/
│       └── index.html
├── data/
│   ├── iot_sensor_data.csv
│   └── cloud_monitoring_logs.json
├── docs/
│   ├── architecture.md
│   └── development_strategy.md
├── reports/
│   └── strategy_report.md
├── src/
│   ├── sensor_simulator.py
│   ├── mqtt_publisher.py
│   ├── lambda_function.py
│   ├── data_ingestion.py
│   ├── data_processor.py
│   └── device_monitor.py
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── .gitignore
├── requirements.txt
├── README.md
└── .gitignore
```

## Running the Dashboard Locally

### 1. Clone the repository

```bash
git clone https://github.com/KomalBaman09/agrosense-smart-agriculture-iot.git
cd agrosense-smart-agriculture-iot
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS access

Configure AWS credentials securely using the AWS CLI and ensure your IAM identity has permission to read the DynamoDB table.

```bash
aws configure
```

### 5. Start the dashboard

```bash
python3 dashboard/app.py
```

Open the dashboard in your browser:

http://127.0.0.1:5000

## Infrastructure Deployment

The Terraform configuration in the `terraform/` directory provisions the AWS IoT resources, DynamoDB table, Lambda function, IAM permissions, and IoT message routing.

Review the configuration and AWS costs before deployment.

```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply
```

**Security Notice:** Never commit AWS credentials, private keys, IoT certificates, Terraform state files, or other secrets to GitHub.

## Monitoring

AWS Lambda execution and processing logs are available in Amazon CloudWatch.

The dashboard displays sensor readings and connectivity/latency metrics based on the project's monitoring dataset. Connectivity and latency values are simulated rather than live AWS IoT device-status measurements.

## Project Screenshots

### Flask Dashboard
![AgroSense Dashboard](screenshots/dashboard.png)

### AWS IoT Core Device
![AWS IoT Thing](screenshots/iot-core-thing.png)

### AWS IoT Rule
![AWS IoT Rule](screenshots/iot-rule.png)

### AWS Lambda
![Lambda Function](screenshots/lambda-function.png)

### Amazon DynamoDB
![DynamoDB Sensor Data](screenshots/dynamodb-data.png)

### Amazon CloudWatch
![CloudWatch Logs](screenshots/cloudwatch-logs.png)

### Terraform Infrastructure
![Terraform Output](screenshots/terraform-output.png)

## Documentation

- Architecture: `docs/architecture.md`
- Development Strategy: `docs/development_strategy.md`
- Strategy Report: `reports/strategy_report.md`

## Project Status

Developed as a Smart Agriculture IoT cloud architecture prototype using simulated sensor data and AWS cloud services.

## Author

**Komal Baman**

GitHub: https://github.com/KomalBaman09


