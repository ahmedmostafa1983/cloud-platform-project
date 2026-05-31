# ------------------------------------
# Cloud Platform - User Simulation Script
# Simulates real users interacting with the system
# ------------------------------------

import boto3
import json
import time
import random
import uuid
import os

# AWS clients
s3 = boto3.client("s3")
lambda_client = boto3.client("lambda")

# Environment variables
RAW_BUCKET = os.getenv("S3_RAW_BUCKET", "raw-bucket")
LAMBDA_FUNCTION = os.getenv("LAMBDA_FUNCTION", "data-processor-lambda")


def generate_fake_user_event():
    """
    Generate random user-like event data
    """

    return {
        "user_id": str(uuid.uuid4()),
        "action": random.choice(["login", "upload", "process", "view"]),
        "timestamp": time.time(),
        "message": "Simulated user activity"
    }


def send_to_s3(event):
    """
    Simulate user sending data to S3
    """

    file_name = f"user-event-{event['user_id']}.json"

    s3.put_object(
        Bucket=RAW_BUCKET,
        Key=file_name,
        Body=json.dumps(event)
    )

    print(f"📤 Sent event to S3: {file_name}")


def trigger_lambda(event):
    """
    Simulate backend processing via Lambda
    """

    response = lambda_client.invoke(
        FunctionName=LAMBDA_FUNCTION,
        InvocationType="RequestResponse",
        Payload=json.dumps(event)
    )

    result = json.loads(response["Payload"].read())

    print("⚙️ Lambda processed event:")
    print(json.dumps(result, indent=2))


def main():
    """
    Simulate multiple users interacting with system
    """

    print("======================================")
    print("👥 Starting User Simulation")
    print("======================================")

    for i in range(5):
        print(f"\n--- Simulation {i+1} ---")

        event = generate_fake_user_event()

        # Step 1: Send data to S3
        send_to_s3(event)

        # Step 2: Trigger processing
        trigger_lambda(event)

        time.sleep(1)

    print("\n======================================")
    print("✅ User Simulation Completed")
    print("======================================")


if __name__ == "__main__":
    main()

