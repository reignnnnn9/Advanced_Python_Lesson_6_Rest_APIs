import requests

#explain_parameters()

API_KEY = "regres-free-v1"

def create_new_user():
    """
    Create a new user and print the response to the terminal
    API Endpoint: https://reqres.in/api/users
    Method: POST
    Look at the documentation to see what data you need to send!
    """
    # YOUR CODE HERE
    # 1. Set up the data you want to send (name, job)
    # 2. Make a POST request with json=your_data
    # 3. Get the JSON response
    # 4. Print the created user's ID, name, and createdAt timestamp
    url = "https://reqres.in/api/users"
    post_data = {
        "username": "new_user_1",
        "email": "user@email.com",
        "password": "123456789"
    }

    api_key_header = {
        "x-api-key": API_KEY 
    }

    response = requests.post(url, json=post_data, header=api_key_header)

    print("Status Code: ", response.status_code)

    if response.status_code == 201:
        print("New user is crated!")
        data = response.json()
        print(f"UserId: {data['id']}")
        print(f"Name: {data['username']}")
        print(f"Created At: {data['createdAt']}")

# Test your function
#create_new_user()

#=========================================================================
def demonstrate_headers():
    # Customize User-Agent (identify your application)
    headers = {
        "User-Agent": "MyPythonApp/1.0 (contact@example.com)"
    }
    response = requests.get("httpbin.org/user-agent", headers=headers)
    print("User-Agent Response: ", response.json())

    # API Key authentication - common pattern
    headers = {
        "Authorization": "Bearer your-api-key-here"
    }

demonstrate_headers()