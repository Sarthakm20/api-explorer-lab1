import os
import requests
from dotenv import load_dotenv      #loading all the required dependencies

load_dotenv()       # read key-value pairs from a .env file and set them as environment variables
API_KEY=os.environ.get("NVIDIA_API_KEY")
print(API_KEY)

URL = "https://integrate.api.nvidia.com/v1/chat/completions"

def check_api_key():

    if not API_KEY:
        print("ERROR: NVIDIA_API_KEY is not set. Add it to your .env file, e.g.:")
        exit(1)

def call_model(messages):
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }

    json={
        "messages": messages,
        "model": "meta/llama-3.1-8b-instruct",
    }

    response = requests.post(URL, headers=headers, json=json, timeout=30)
    response.raise_for_status()
    data = response.json()

    return data["choices"][0]["message"]["content"]