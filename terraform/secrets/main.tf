# ------------------------------------
# Secrets Management (AWS Secrets Manager)
# ------------------------------------

# Secret for application configuration (example: API keys, tokens)
resource "aws_secretsmanager_secret" "app_secret" {
  name = "cloud-platform-app-secret"

  description = "Application secrets for cloud platform project"

  tags = {
    Name = "app-secret"
    Env  = "dev"
  }
}

# ------------------------------------
# Secret Version (actual values)
# NOTE: In real projects, values come from CI/CD or external injection
# ------------------------------------

resource "aws_secretsmanager_secret_version" "app_secret_value" {
  secret_id = aws_secretsmanager_secret.app_secret.id

  secret_string = jsonencode({
    API_KEY    = "REPLACE_WITH_SECURE_VALUE"
    DB_PASSWORD = "REPLACE_WITH_SECURE_VALUE"
  })
}

