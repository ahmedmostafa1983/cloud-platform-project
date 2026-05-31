# ------------------------------------
# Raw bucket name
# ------------------------------------
variable "raw_bucket_name" {
  description = "S3 bucket for raw input data"
  type        = string
}

# ------------------------------------
# Processed bucket name
# ------------------------------------
variable "processed_bucket_name" {
  description = "S3 bucket for processed output data"
  type        = string
}

