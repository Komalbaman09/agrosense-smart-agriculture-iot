output "aws_region" {
  value = var.aws_region
}

output "project_name" {
  value = var.project_name
}

output "iot_thing_name" {
  value = aws_iot_thing.agrosense_device.name
}

output "dynamodb_table_name" {
  value = aws_dynamodb_table.sensor_data.name
}

output "iot_policy_name" {
  value = aws_iot_policy.agrosense_policy.name
}
