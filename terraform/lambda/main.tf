# ------------------------------------
# Lambda - Data Processing Layer
# ------------------------------------

# IAM role will be passed from IAM module
variable "lambda_role_arn" {}

# ------------------------------------
# Lambda Function
# ------------------------------------

resource "aws_lambda_function" "data_processor" {
  function_name = "data-processor-lambda"
  role          = var.lambda_role_arn
  handler       = "lambda_processor.handler"
  runtime       = "python3.11"

  # Zip file containing lambda code
  filename         = "${path.module}/lambda.zip"
  source_code_hash = filebase64sha256("${path.module}/lambda.zip")

  timeout     = 10
  memory_size = 128

  environment {
    variables = {
      ENV = "dev"
    }
  }

  tags = {
    Name = "data-processor"
  }
}

