# ------------------------------------
# Cloud Platform - Lambda Data Processor
# ------------------------------------

import json
import boto3
import os

# Initialize AWS clients
s3 = boto3.client('s3')
secrets_client = boto3.client('secretsmanager')

# Environment variables
ENV = os.getenv("ENV", "dev")
SECRET_NAME = os.getenv("SECRET_NAME", "cloud-platform-app-secret")


def get_secret():
    """
    Fetch secrets from AWS Secrets Manager
    """
    try:
        response = secrets_client.get_secret_value(
            SecretId=SECRET_NAME
        )

        secret_string = response["SecretString"]
        return json.loads(secret_string)

    except Exception as e:
        print("Error fetching secret:", str(e))
        return None


def process_data(data):
    """
    Simulate data transformation logic
    """
    # Example transformation: add metadata
    processed = {
        "original": data,
        "status": "processed",
        "env": ENV
    }

    return processed


def handler(event, context):
    """
    Main Lambda entry point
    """

    print("Incoming event:", json.dumps(event))

    # Get secrets securely
    secrets = get_secret()

    if secrets:
        print("Secrets loaded successfully")
    else:
        print("Warning: Secrets not available")

    # Extract data from event (S3 or direct invocation)
    try:
        body = event.get("body", event)

        processed_data = process_data(body)

        print("Processed data:", processed_data)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Processing completed successfully",
                "data": processed_data
            })
        }

    except Exception as e:
        print("Processing error:", str(e))

        return {
            "statusCode": 500,
            "body": json.dumps({
                "message": "Processing failed",
                "error": str(e)
            })
        }

