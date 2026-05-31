# ------------------------------------
# Lambda Function: Data Processor
# ------------------------------------

import json

def handler(event, context):
    """
    Simple data processing simulation:
    - Reads event from S3 trigger (or manual test)
    - Logs input
    - Returns success response
    """

    print("Received event:", json.dumps(event))

    # Simulate processing logic
    processed_data = {
        "status": "success",
        "message": "Data processed successfully",
        "input": event
    }

    print("Processed data:", processed_data)

    return {
        "statusCode": 200,
        "body": json.dumps(processed_data)
    }

