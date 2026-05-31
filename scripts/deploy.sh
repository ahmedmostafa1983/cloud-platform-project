#!/bin/bash

# ------------------------------------
# Cloud Platform - Deployment Script
# Automates Terraform workflow
# ------------------------------------

set -e  # stop script if any command fails

echo "======================================"
echo "🚀 Starting Deployment Process"
echo "======================================"

# -----------------------------
# Step 1: Terraform Init
# -----------------------------
echo "📦 Initializing Terraform..."
terraform init

# -----------------------------
# Step 2: Terraform Format Check
# -----------------------------
echo "🎨 Checking Terraform formatting..."
terraform fmt -check

# -----------------------------
# Step 3: Terraform Validate
# -----------------------------
echo "🔍 Validating Terraform code..."
terraform validate

# -----------------------------
# Step 4: Terraform Plan
# -----------------------------
echo "📊 Creating Terraform plan..."
terraform plan -out=tfplan

# -----------------------------
# Step 5: Apply Changes
# -----------------------------
echo "⚙️ Applying Terraform changes..."
terraform apply -auto-approve tfplan

# -----------------------------
# Done
# -----------------------------
echo "======================================"
echo "✅ Deployment completed successfully"
echo "======================================"

