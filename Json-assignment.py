import json

# Task 1 — Build a JSON Structure

# Create Python dictionary
user_profile = {
    "name": "Rajitha",
    "age": 25,
    "email": "rajitha@example.com",
    "is_active": True,
    "skills": ["Python", "SQL", "JSON"]
}

# Convert dictionary to JSON string with indentation
json_data = json.dumps(user_profile, indent=4)

# Print JSON
print(json_data)

# Task 2 — Parse an API Response

# JSON string from API
api_response = '{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'

# Convert JSON string to Python dictionary
parsed_data = json.loads(api_response)

# Extract values
username = parsed_data["data"]["username"]
score = parsed_data["data"]["score"]

# Print outputs
print(username)
print(score)
print(f"User {username} scored {score} points")

# Task 3 — Handle Nested JSON


# Nested JSON
data = {
    "name": "Priya",
    "address": {
        "city": "Bengaluru",
        "state": "Karnataka",
        "zip": "560001"
    }
}

# Extract city and zip
city = data["address"]["city"]
zip_code = data["address"]["zip"]

print("City:", city)
print("Zip Code:", zip_code)

# Add new key
data["address"]["country"] = "India"

# Print updated JSON
print(json.dumps(data, indent=4))