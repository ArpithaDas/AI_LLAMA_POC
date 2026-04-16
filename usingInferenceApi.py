import requests
import time

API_URL = "https://huggingface.co/VCNRTechnologies/autotrain-zw080-fv3pu"

API_TOKEN = "YOUR_HUGGINGFACE_TOKEN"  # Set via environment variable

# Define the headers
headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "x-wait-for-model": "true"
}

# Define the payload (input for the model)
payload = {
    "inputs": "Hello, how are you?"  # Example input
}

for _ in range(5):
    response = requests.post(API_URL, headers=headers, json=payload)
    try:
        response_data = response.json()
        print(response_data)  # Parse the response as JSON
    except ValueError:
        print("Error: Response is not a valid JSON.")
        print(f"Response text: {response.text}")
        break
    
    if response.status_code == 200:
        print(response_data)  # Print the result (model output)
        break
    elif response.status_code == 503:
        print("I am here")
        if 'error' in response_data and 'estimated_time' in response_data['error']:
            estimated_time = response_data['error']['estimated_time']
            print(f"estimated_time {estimated_time}")
            print(f"Model is loading. Retrying in {estimated_time} seconds...")
            time.sleep(estimated_time)
        else:
            print("Unexpected error structure in the response.")
            print(f"Response: {response_data}")
            break
    else:
        print(f"Error {response.status_code}: {response.text}")
        break
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        print(response.json())  # Print the result (model output)
        break
    elif response.status_code == 503:
        # Wait for the estimated loading time and retry
        print(f"Model is loading. Retrying in {response.json()['error']['estimated_time']} seconds...")
        time.sleep(response.json()['error']['estimated_time'])
    else:
        print(f"Error {response.status_code}: {response.text}")
        break