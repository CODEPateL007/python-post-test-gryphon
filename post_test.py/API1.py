import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url)
    
    # Check status code
    if response.status_code == 200:
        users = response.json()
        
        print("--- User Data ---")
        for user in users:
            print(f"Name: {user['name']} | Email: {user['email']} | Phone: {user['phone']}")
            
        # Save all user data to 'users.json'
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)
            
        print(f"\nTotal number of users fetched: {len(users)}")
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"An API request error occurred: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")