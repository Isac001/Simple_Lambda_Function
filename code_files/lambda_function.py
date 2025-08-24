# Imports necessary libraries.
# 'json' for handling JSON data, 'urllib.parse' to decode URLs,
# and 'boto3' for interacting with AWS services.
import json
import urllib.parse
import boto3

# Creates an S3 client object using Boto3.
# This client is the interface for your code to communicate with AWS S3.
s3 = boto3.client('s3')

# This is the main function that AWS Lambda executes.
# 'event' is a dictionary containing all event data, and 'context'
# provides information about the function's execution environment.
def lambda_handler(event, context):
    """
    Main function to be executed.
    'event' contains all the information about the event that triggered it
    (in this case, an S3 file upload).
    """
    
    # The 'try' block attempts to run the code below. If an error occurs,
    # the execution jumps to the 'except' block to handle the exception.
    try:
        # S3 can send multiple records in a single event.
        # We're accessing the first record in the 'Records' list.
        record = event['Records'][0]

        # Navigates the event's nested dictionary structure to get the bucket name.
        bucket_name = record['s3']['bucket']['name']

        # Gets the object key (file name) from the event.
        # 'urllib.parse.unquote_plus' decodes URL-encoded characters
        # like spaces or special symbols in the file name.
        key = urllib.parse.unquote_plus(record['s3']['object']['key'], encoding='utf-8')

        # Gets the size of the object in bytes.
        file_size = record['s3']['object']['size']

        # The 'print()' function sends log messages to AWS CloudWatch Logs.
        # f-strings (starting with 'f') provide a clean way to embed variables in strings.
        print(f"New file added: {key}")
        print(f"Bucket: {bucket_name}")
        print(f"File size: {file_size} bytes")

        # Returns a JSON response to the service that invoked the function.
        # A 'statusCode' of 200 indicates success. 'json.dumps' converts the
        # dictionary into a JSON string.
        return {
            'statusCode': 200,
            'body': json.dumps('File log generated successfully!')
        }

    # The 'except' block handles any errors that occur within the 'try' block.
    # The variable 'e' holds the exception object.
    except Exception as e:
        # Logs the error message to CloudWatch.
        print(f"An error occurred: {e}")
        
        # Returns an error response. A 'statusCode' of 500 indicates a server-side error.
        return {
            'statusCode': 500,
            'body': json.dumps(f"Error processing the event: {e}")
        }
