import urllib.request
import urllib.parse
import json
import os
import sys

# --- Configuration ---
# Replace with your actual API endpoint for updating an asset's custom fields.
# This example uses a placeholder URL. In a real scenario, this would be your
# asset management system's API URL, e.g., "https://your-asset-api.com/assets/123/custom-fields"
#
# To test with a real API, you can set the environment variable:
# export ASSET_API_BASE_URL="https://your-real-api.com/assets"
API_BASE_URL = os.getenv("ASSET_API_BASE_URL", "https://mock-api.example.com/assets")
ASSET_ID = "asset-123" # The ID of the asset to update
API_ENDPOINT = f"{API_BASE_URL}/{ASSET_ID}/custom-fields"

# --- Custom field data to update ---
# This dictionary represents the custom fields you want to update for the asset.
# The keys would be your custom field names, and values their new data.
custom_field_data = {
    "custom_field_serial_number": "SN-XYZ-789",
    "custom_field_location": "Server Room A, Rack 5",
    "custom_field_status": "Active",
    "custom_field_last_audit_date": "2023-10-26"
}

# Encode the data to JSON and then to bytes for the request body
data_bytes = json.dumps(custom_field_data).encode('utf-8')

# --- API Request Headers ---
# Typically, you'd need headers like Content-Type and Authorization.
headers = {
    "Content-Type": "application/json",
    # "Authorization": "Bearer YOUR_API_TOKEN" # Uncomment and replace if authentication is required
}

print(f"Attempting to update asset '{ASSET_ID}' custom fields at: {API_ENDPOINT}")
print(f"Payload: {json.dumps(custom_field_data, indent=2)}")

try:
    # Create a Request object. For PUT/PATCH, you must explicitly set the method.
    # urllib.request.Request defaults to GET if data is None, or POST if data is provided.
    req = urllib.request.Request(API_ENDPOINT, data=data_bytes, headers=headers, method='PUT')

    # Send the request and handle the response
    with urllib.request.urlopen(req, timeout=10) as response:
        status_code = response.getcode()
        print(f"\nAPI Response Status Code: {status_code}")

        # --- Handling the HTTP 204 No Content response ---
        # This is the core concept of the article: 204 means success with no response body.
        if status_code == 204:
            print("SUCCESS: Asset custom fields updated successfully!")
            print("HTTP 204 'No Content' received. This indicates the server processed the request")
            print("successfully, but there is no content to return in the response body.")
            print("This is a common and expected response for update operations that don't need to return data.")
        elif status_code == 200:
            print("SUCCESS: Asset custom fields updated successfully (HTTP 200 OK).")
            print("Server returned content:")
            try:
                response_body = response.read().decode('utf-8')
                print(json.dumps(json.loads(response_body), indent=2))
            except json.JSONDecodeError:
                print(response_body)
        else:
            print(f"WARNING: Unexpected successful status code: {status_code}")
            print("Server returned content:")
            try:
                response_body = response.read().decode('utf-8')
                print(json.dumps(json.loads(response_body), indent=2))
            except json.JSONDecodeError:
                print(response_body)

except urllib.error.HTTPError as e:
    # Handles HTTP errors (e.g., 400 Bad Request, 404 Not Found, 500 Internal Server Error)
    print(f"ERROR: Failed to update asset custom fields. HTTP Status Code: {e.code}")
    print("Error details:")
    try:
        error_body = e.read().decode('utf-8')
        print(json.dumps(json.loads(error_body), indent=2))
    except json.JSONDecodeError:
        print(error_body)
    except Exception:
        print(f"Could not decode error body: {e.read()}")
except urllib.error.URLError as e:
    # Handles network-related errors (e.g., connection refused, DNS lookup failure)
    print(f"ERROR: Could not connect to the API endpoint or a network issue occurred.")
    print(f"Details: {e.reason}")
except TimeoutError:
    # Handles cases where the request takes longer than the specified timeout
    print(f"ERROR: The request timed out after 10 seconds. The server might be slow or unreachable.")
except Exception as e:
    # Catches any other unexpected errors
    print(f"An unexpected error occurred during the API request: {e}")
    sys.exit(1)
