import requests

service_address = "http://127.0.0.1:5008/register"

# Payload 1: Tests registration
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

# Payload 1: Tests login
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


service_address = "http://127.0.0.1:5008/verify"

# Payload 1: Tests verification
token = response.json()["token"]
payload = {
   "token": token
   }
response = requests.post(
    service_address,
    json=payload,
    timeout=3,
)

print(response.status_code, response.json())

# Payload 2: Tests verification with bad token
payload = {
   "token": "fake123"
   }
response = requests.post(
    service_address,
    json=payload,
    timeout=3,
)

print(response.status_code, response.json())