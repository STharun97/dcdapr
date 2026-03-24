import requests
import json

url = "http://localhost:8002/api/analyze/url"
data = {"url": "https://www.amazon.in/Apple-iPhone-15-128-GB/dp/B0CHX1W1XY"}

print(f"Testing API: {url}")
try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("Success!")
        print(json.dumps(response.json(), indent=2))
    else:
        print("Failed!")
        print(response.text)
except Exception as e:
    print(f"Error: {e}")
