
# AgroSense Ltd. – Smart Agriculture IoT Cloud Strategy Report

## 1. Project Overview

AgroSense Ltd. aims to implement a cloud-based Smart Agriculture IoT system to monitor farm environmental conditions. The solution collects temperature, soil moisture, and humidity measurements from simulated agricultural sensors and securely transmits them to AWS for storage, processing, visualization, and monitoring.

The project demonstrates a scalable cloud architecture that supports data-driven agricultural decisions and remote farm monitoring.

## 2. Architecture and Data Flow

The system uses Python to simulate five IoT sensor devices across three farms. Sensor readings are published using MQTT over TLS to AWS IoT Core.

AWS IoT Core receives the messages and forwards them through an IoT Rule to AWS Lambda. Lambda validates and processes the sensor data and stores the records in Amazon DynamoDB.

A Flask-based dashboard retrieves stored records and displays sensor readings, summary metrics, temperature and soil moisture charts, connectivity statistics, and simulated network latency.

## 3. Security and Scalability

The architecture uses AWS IoT device certificates and an IoT policy to control device connectivity and publishing permissions. MQTT communication uses TLS encryption. AWS IAM provides role-based permissions for Lambda to access DynamoDB and CloudWatch Logs.

The DynamoDB table uses on-demand capacity, allowing it to accommodate changing workloads without manually provisioning read and write capacity. AWS Lambda processes incoming events without requiring a continuously running server.

For production deployment, the solution could be enhanced with device-specific policies, automated alerts, data validation, encryption controls, API authentication, and multi-farm analytics.

## 4. Monitoring and Performance

The project generates sensor monitoring records containing device connectivity status and simulated network latency. The dashboard displays connected and disconnected sensor counts and average latency.

AWS CloudWatch Logs provides visibility into Lambda execution and processing errors. Successful DynamoDB storage confirms that the sensor ingestion and cloud processing workflow is operational.

## 5. Conclusion

AgroSense demonstrates an end-to-end Smart Agriculture IoT cloud solution using AWS IoT Core, Lambda, DynamoDB, IAM, CloudWatch, Python, MQTT, and Flask.

The architecture supports secure sensor data ingestion, serverless processing, scalable storage, and dashboard-based monitoring. It provides a foundation for future real-time agricultural analytics and intelligent irrigation applications.

**Project Status:** Working prototype with simulated sensor data and AWS cloud integration.

