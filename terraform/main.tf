
terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.61"
    }

    tls = {
      source  = "hashicorp/tls"
      version = "~> 4.0"
    }

    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

data "aws_caller_identity" "current" {}

resource "aws_iot_thing" "agrosense_device" {
  name = "AgroSenseDevice01"

  attributes = {
    project = "AgroSense"
    farm    = "Farm_A"
  }
}

resource "aws_dynamodb_table" "sensor_data" {
  name         = "agrosense-sensor-data"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "device_id"
  range_key    = "timestamp"

  attribute {
    name = "device_id"
    type = "S"
  }

  attribute {
    name = "timestamp"
    type = "S"
  }

  tags = {
    Project     = "AgroSense"
    Environment = "Development"
  }
}

resource "aws_iot_policy" "agrosense_policy" {
  name = "AgroSenseIoTPolicy"

  policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect   = "Allow"
        Action   = ["iot:Connect"]
        Resource = ["arn:aws:iot:${var.aws_region}:${data.aws_caller_identity.current.account_id}:client/AgroSenseDevice01"]
      },
      {
        Effect   = "Allow"
        Action   = ["iot:Publish"]
        Resource = ["arn:aws:iot:${var.aws_region}:${data.aws_caller_identity.current.account_id}:topic/agrosense/sensors/data"]
      }
    ]
  })
}

resource "tls_private_key" "device_key" {
  algorithm = "RSA"
  rsa_bits  = 2048
}

resource "tls_cert_request" "device_csr" {
  private_key_pem = tls_private_key.device_key.private_key_pem

  subject {
    common_name  = "AgroSenseDevice01"
    organization = "AgroSense Ltd."
  }
}

resource "aws_iot_certificate" "device_cert" {
  csr    = tls_cert_request.device_csr.cert_request_pem
  active = true
}

resource "aws_iot_thing_principal_attachment" "device_attachment" {
  thing     = aws_iot_thing.agrosense_device.name
  principal = aws_iot_certificate.device_cert.arn
}

resource "aws_iot_policy_attachment" "policy_attachment" {
  policy = aws_iot_policy.agrosense_policy.name
  target = aws_iot_certificate.device_cert.arn
}

resource "local_file" "device_certificate" {
  content         = aws_iot_certificate.device_cert.certificate_pem
  filename        = "${path.module}/../config/certs/device.pem.crt"
  file_permission = "0600"
}

resource "local_sensitive_file" "device_private_key" {
  content         = tls_private_key.device_key.private_key_pem
  filename        = "${path.module}/../config/certs/private.pem.key"
  file_permission = "0600"
}

resource "aws_iam_role" "lambda_role" {
  name = "AgroSenseLambdaRole"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Service = "lambda.amazonaws.com"
      }
      Action = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy" "lambda_policy" {
  name = "AgroSenseLambdaDynamoDBPolicy"
  role = aws_iam_role.lambda_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "dynamodb:PutItem"
        ]
        Resource = aws_dynamodb_table.sensor_data.arn
      },
      {
        Effect = "Allow"
        Action = [
          "logs:CreateLogGroup",
          "logs:CreateLogStream",
          "logs:PutLogEvents"
        ]
        Resource = "arn:aws:logs:${var.aws_region}:${data.aws_caller_identity.current.account_id}:*"
      }
    ]
  })
}

resource "aws_lambda_function" "sensor_processor" {
  function_name = "AgroSenseSensorProcessor"
  role          = aws_iam_role.lambda_role.arn
  handler       = "lambda_function.lambda_handler"
  runtime       = "python3.12"
  filename      = "${path.module}/../lambda_function.zip"
  source_code_hash = filebase64sha256(
    "${path.module}/../lambda_function.zip"
  )

  timeout = 15

  environment {
    variables = {
      TABLE_NAME = aws_dynamodb_table.sensor_data.name
    }
  }
}


resource "aws_iot_topic_rule" "sensor_rule" {
  name        = "AgroSenseSensorRule"
  description = "Routes agriculture sensor messages to Lambda"
  enabled     = true

  sql         = "SELECT * FROM 'agrosense/sensors/data'"
  sql_version = "2016-03-23"

  lambda {
    function_arn = aws_lambda_function.sensor_processor.arn
  }
}

resource "aws_lambda_permission" "allow_iot" {
  statement_id  = "AllowExecutionFromIoT"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.sensor_processor.function_name
  principal     = "iot.amazonaws.com"
  source_arn    = aws_iot_topic_rule.sensor_rule.arn
}

