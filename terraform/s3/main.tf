# ------------------------------------
# S3 - Storage Layer (Data Ingestion)
# ------------------------------------

# Raw data bucket (input)
resource "aws_s3_bucket" "raw_data" {
  bucket = var.raw_bucket_name

  tags = {
    Name        = "raw-data-bucket"
    Environment = "dev"
  }
}

# Processed data bucket (output)
resource "aws_s3_bucket" "processed_data" {
  bucket = var.processed_bucket_name

  tags = {
    Name        = "processed-data-bucket"
    Environment = "dev"
  }
}

# ------------------------------------
# Block public access (security best practice)
# ------------------------------------

resource "aws_s3_bucket_public_access_block" "raw_block" {
  bucket = aws_s3_bucket.raw_data.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_public_access_block" "processed_block" {
  bucket = aws_s3_bucket.processed_data.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# ------------------------------------
# Enable versioning (data safety)
# ------------------------------------

resource "aws_s3_bucket_versioning" "raw_versioning" {
  bucket = aws_s3_bucket.raw_data.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_versioning" "processed_versioning" {
  bucket = aws_s3_bucket.processed_data.id

  versioning_configuration {
    status = "Enabled"
  }
}

