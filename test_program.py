import requests

service_address = "http://127.0.0.1:5008/register"

# Payload 1: Tests registration (running it twice gives taken error)
payload = {
   "username": "sawyer",
   "password": "test123"
   }
response = requests.post(
    service_address,
    json=payload,
    timeout=3,
)

print(response.status_code, response.json())


service_address = "http://127.0.0.1:5008/login"

# Payload 1: Tests registration (running it twice gives taken error)
payload = {
   "username": "sawyer",
   "password": "test123"
   }
response = requests.post(
    service_address,
    json=payload,
    timeout=3,
)

print(response.status_code, response.json())