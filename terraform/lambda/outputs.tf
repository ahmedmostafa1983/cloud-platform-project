# ------------------------------------
# Lambda Function Name
# ------------------------------------
output "lambda_function_name" {
  value = aws_lambda_function.data_processor.function_name
}

# ------------------------------------
# Lambda ARN
# ------------------------------------
output "lambda_function_arn" {
  value = aws_lambda_function.data_processor.arn
}

