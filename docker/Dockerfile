# ------------------------------------
# Cloud Platform - Docker Image
# Used for local testing of scripts
# ------------------------------------

# Base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (optional but common in enterprise setups)
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for better caching)
COPY requirements.txt /app/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy entire project
COPY . /app

# Environment variables (default values for container)
ENV ENV=dev
ENV PYTHONUNBUFFERED=1

# Default command (can be overridden)
CMD ["python", "scripts/simulate_user.py"]

