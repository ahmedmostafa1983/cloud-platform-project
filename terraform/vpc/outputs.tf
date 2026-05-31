# -----------------------------
# VPC ID
# -----------------------------
output "vpc_id" {
  value = aws_vpc.main.id
}

# -----------------------------
# Public Subnet ID
# -----------------------------
output "public_subnet_id" {
  value = aws_subnet.public.id
}

# -----------------------------
# Private Subnet ID
# -----------------------------
output "private_subnet_id" {
  value = aws_subnet.private.id
}

