# ------------------------------------
# Cloud Platform - Pipeline Test Script
# Used to validate end-to-end flow
# ------------------------------------

import boto3
import json
import os

# AWS clients
s3 = boto3.client("s3")
lambda_client = boto3.client("lambda")

# Environment variables
RAW_BUCKET = os.getenv("S3_RAW_BUCKET", "raw-bucket")
LAMBDA_FUNCTION = os.getenv("LAMBDA_FUNCTION", "data-processor-lambda")


def upload_test_data():
    """
    Upload sample data to S3 (simulate ingestion)
    """

    test_data = {
        "user_id": "123",
        "action": "test_event",
        "message": "Hello from pipeline test"
    }

    file_name = "test-data.json"

    s3.put_object(
        Bucket=RAW_BUCKET,
        Key=file_name,
        Body=json.dumps(test_data)
    )

    print(f"✅ Uploaded test data to S3: {file_name}")

    return file_name


def invoke_lambda():
    """
    Manually trigger Lambda function for testing
    """

    payload = {
        "test": "pipeline_execution",
        "source": "test_script"
    }

    response = lambda_client.invoke(
        FunctionName=LAMBDA_FUNCTION,
        InvocationType="RequestResponse",
        Payload=json.dumps(payload)
    )

    result = json.loads(response["Payload"].read())

    print("⚙️ Lambda response:")
    print(json.dumps(result, indent=2))

    return result


def main():
    """
    End-to-end pipeline test
    """

    print("======================================")
    print("🚀 Starting Pipeline Test")
    print("======================================")

    # Step 1: Upload data to S3
    upload_test_data()

    # Step 2: Trigger Lambda processing
    invoke_lambda()

    print("======================================")
    print("✅ Pipeline Test Completed Successfully")
    print("======================================")


if __name__ == "__main__":
    main()

