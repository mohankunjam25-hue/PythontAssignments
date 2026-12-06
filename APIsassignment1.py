import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Get all users
response = requests.get(f"{BASE_URL}/users")
response.raise_for_status()

users = response.json()

print("Users:", len(users))


# 2. Get posts of user 1 using params
response = requests.get(
    f"{BASE_URL}/posts",
    params={"userId": 1}
)
response.raise_for_status()

posts = response.json()

print("Posts by user 1:", len(posts))


# 3. POST a new post
new_post = {
    "title": "HTTP report",
    "body": "Done",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=new_post
)

response.raise_for_status()

created_post = response.json()

print("Created:", response.status_code, created_post["id"])


# 4. Request user 99 and handle error
try:
    response = requests.get(f"{BASE_URL}/users/99")
    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("User 99 not found")


# 5. Save report dictionary to report.json
report = {
    "users": len(users),
    "posts_by_user_1": len(posts),
    "created_post_id": created_post["id"]
}

with open("report.json", "w") as file:
    json.dump(report, file, indent=4)

print(report)
