# Secrets Management - Cloud Identity & Network Automation Platform

## Overview

This document explains how secrets are managed securely in this cloud platform project.  
The system follows enterprise-grade security practices to ensure no sensitive data is exposed in code, logs, or repositories.

---

## Core Principle

> **Never store secrets in source code or version control systems**

All sensitive data is handled externally using secure AWS and CI/CD mechanisms.

---

## Types of Secrets Used

- API Keys
- Database Passwords
- JWT Signing Keys
- AWS Credentials (only via CI/CD or environment)
- Service-to-service authentication tokens

---

## Secret Storage Strategy

### 1. AWS Secrets Manager (Primary)
- Used for storing production secrets
- Secrets are encrypted at rest
- Access controlled via IAM roles
- Retrieved at runtime only

---

### 2. GitHub Secrets (CI/CD)
- Used for deployment pipeline only
- Stored securely inside GitHub Actions
- Injected into workflow at runtime
- Never exposed in logs

---

### 3. Environment Variables (Local Dev)
- Used for local testing only
- Stored in `.env` file (excluded from Git)
- Example provided in `.env.example`

---

## Secret Flow Architecture

GitHub Secrets / AWS Secrets Manager
│
▼
CI/CD Pipeline (GitHub Actions)
│
▼
Terraform / Application Layer
│
▼
Runtime Services (Lambda / App)

---

## AWS Secrets Manager Usage

### Example Secret Structure
```json id="secret_json"
{
  "API_KEY": "example-key",
  "DB_PASSWORD": "example-password"
}
Retrieval in Application
•	Secrets are fetched at runtime using AWS SDK (boto3)
•	No static credentials stored in code
________________________________________
IAM Security for Secrets
•	Only specific IAM roles can access secrets
•	Lambda role has limited permission:
o	secretsmanager:GetSecretValue
•	Terraform role separated from runtime roles
________________________________________
CI/CD Secret Handling
•	GitHub Actions uses encrypted secrets:
o	AWS_ACCESS_KEY_ID
o	AWS_SECRET_ACCESS_KEY
o	JWT_SECRET
•	Injected securely into pipeline environment
•	Not printed in logs
________________________________________
Security Rules
•	❌ No secrets in Git repositories
•	❌ No secrets in Terraform files
•	❌ No secrets in application code
•	❌ No secrets printed in logs
•	✅ All secrets injected at runtime only
________________________________________
Rotation Strategy (Conceptual)
•	Secrets should be rotated periodically
•	AWS Secrets Manager supports automatic rotation
•	JWT keys should be rotated for security
________________________________________
Best Practices Followed
•	Separation of secrets from code
•	Encryption at rest and in transit
•	Least privilege IAM access
•	Runtime secret retrieval only
•	Secure CI/CD injection
________________________________________
Future Improvements
•	Enable automatic secret rotation in AWS Secrets Manager
•	Add AWS KMS customer-managed keys (CMK)
•	Integrate secret scanning tools in CI/CD
•	Add audit logging via AWS CloudTrail

