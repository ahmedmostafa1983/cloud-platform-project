# ------------------------------------
# Raw bucket ID
# ------------------------------------
output "raw_bucket_id" {
  value = aws_s3_bucket.raw_data.id
}

# ------------------------------------
# Processed bucket ID
# ------------------------------------
output "processed_bucket_id" {
  value = aws_s3_bucket.processed_data.id
}

