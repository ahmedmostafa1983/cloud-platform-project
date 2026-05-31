# -----------------------------
# VPC CIDR Block
# -----------------------------
variable "vpc_cidr" {
  description = "CIDR block for VPC"
  type        = string
}

# -----------------------------
# Public Subnet CIDR
# -----------------------------
variable "public_subnet_cidr" {
  description = "CIDR block for public subnet"
  type        = string
}

# -----------------------------
# Private Subnet CIDR
# -----------------------------
variable "private_subnet_cidr" {
  description = "CIDR block for private subnet"
  type        = string
}

# -----------------------------
# Availability Zone
# -----------------------------
variable "az" {
  description = "AWS Availability Zone"
  type        = string
}

