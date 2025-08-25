import requests
import json

def make_first_request():
    """Make your very first API Request"""

    # Step 1: Define the endpoint
    url = "https://jsonplaceholder.typicode.com/posts/1"

    # Step 2: Make the request
    response = requests.get(url)

    # Step 3: Check what we got back
    print("Status Code: ", response.status_code)
    print("Response Headers: ", response.headers['content-type'])
    print("Raw Response: ", response.text)

    # Step 4: Parse JSON data
    if response.status_code == 200:
        data = response.json() # Converts JSON str to Python dict
        print("\nParsed Data: ")
        print(f"Title: {data['title']}")
        print(f"Body: {data['body']}")
        print(f"User ID: {data['userId']}")

    return response

make_first_request()

#========================================================================

def get_random_dog():
    """
    Get a random dog picture and print it to the terminal
    
    API Endpoint: https://dog.ceo/api/breeds/image/random
    Look at the documentation to see the response format!
    """
    url = "https://dog.ceo/api/breeds/image/random"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print(data['message'])

# Test your function
# get_random_dog()

#======================================================================

# Understanding Status Codes

# ✅ 2xx - Success
# 200 OK - Request successful, here's your data
# 201 Created - Successfully created something new
# 204 No Content - Request successful, but no data to return

# ↩️ 3xx - Redirection
# 301 Moved Permanently - Resource moved to a new URL forever
# 302 Found - Resource temporarily moved to a different URL

# ❌ 4xx - Client Error (Your Mistake)
# 400 Bad Request - Your request was malformed or missing data
# 401 Unauthorized - You need to authenticate first
# 404 Not Found - The resource doesn't exist
# 429 Too Many Requests - You're making requests too quickly

# 🔥 5xx - Server Error (Their Problem)
# 500 Internal Server Error - Something broke on their end
# 503 Service Unavailable - Server is temporarily down
# 504 Gateway Timeout - Server took too long to respond

#===================================================================

def create_new_post():
    """Demonstrate creating data with POST"""

    url = "https://jsonplaceholder.typicode.com/posts"

    # Data we want to send
    new_post_data = {
        "title": "My First API Post",
        "body": "This is the content of my post created via API!",
        "userID": 1
    }

    # Make POST request
    response = requests.post(url, json=new_post_data)

    print("Status Code: ", response.status_code) # Should be 201 (Created)

    if response.status_code == 201:
        created_post = response.json()
        print("Post Created successfully")
        print(f"New Post ID: {created_post['id']}")
        print(f"Title: {created_post['title']}")
    else:
        print("Failed to create post")
    
create_new_post()

#===============================================

def explain_parameters():
    # Query Parameters in URL - typically used for GET requests
    url = "https://jsonplaceholder.typicode.com/posts"
    params1 = {
        "userId": 1,
        "_limit": 5 # Limit results to 5 posts
    }

    response = requests.get(url, params=params1)
    print("Query Params in URL:", response.url)

    # Request Body JSON - typically for POST/PUT requests
    post_url = "https://jsonplaceholder.typicode.com/posts"
    body_data = {
        "title": "New Post",
        "body": "Post Content",
        "userId": 1
    }

    response = requests.post(post_url, json=body_data)
    print("Request Body Status:", response.status_code)

explain_parameters()

#=============================================================

API_KEY = "reqres-free-v1"

def create_new_user():
    """
    Create a new user and print the response to the terminal
    
    API Endpoint: https://reqres.in/api/users
    Method: POST
    
    Look at the documentation to see what data you need to send!
    """
    
    url = "https://reqres.in/api/users"
    
    post_data = {
        "username": "new_user_1",
        "email": "user@email.com",
        "password": "123456789"
    }
    
    api_key_header = {
        "x-api-key": API_KEY
    }
    
    response = requests.post(url, json=post_data, headers=api_key_header)
    
    print("Status Code: ", response.status_code)   # 201
    
    if response.status_code == 201:
        print("New user is created!!")
        data = response.json()
        print(f"UserId: {data['id']}")
        print(f"Name: {data['username']}")
        print(f"Created At: {data['createdAt']}") 

# Test your function
create_new_user()

#==============================================================================

def demonstrate_headers():
    """Show how to use headers for authentication and customization"""

    # Custom User-Agent (identfy your application)
    headers = {
        "User-Agent": "MyPythonApp/1.0 (contact@example.com)"
    }
    response = requests.get("https://httpbin.org/user-agent", headers=headers)
    print("User-Agent Response: ", response.json())
    
    # API Key authentication (common pattern)
    headers = {
        "Authorization": "Bearer your-api-key-here",
        "Content-Type": "application/json"
    }
    
    # Accept header (specify response format)
    headers = {
        "Accept": "application/json",  # I want JSON back
        "Accept-Language": "en-US"    # I prefer English
    }
    
demonstrate_headers()