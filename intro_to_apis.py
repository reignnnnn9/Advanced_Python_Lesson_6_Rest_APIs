# Customer (Your Code) ←→ Waiter (API) ←→ Kitchen (Server)
#       Places Order      Takes Order       Prepares Food
#       Gets Food         Delivers Food     Sends Food


# The Menu = API Documentation (tells you what you can order) 

# Your Order = HTTP Request (what you're asking for) 
                           
# The Kitchen = Server (where the work gets done) 

# Your Food = Response (what you get back)

# Endpoints

# https://api.weather.com/v1/current    ← Get current weather
# https://api.weather.com/v1/forecast   ← Get weather forecast
# https://api.weather.com/v1/history    ← Get weather history


# HTTP Methods (How You Order)

# GET → "I want to see the weather" (read data)
# POST → "I want to create a new user account" (create data)
# PUT → "I want to update my profile" (update/replace data)
# DELETE → "I want to delete my account" (remove data)

# Request Headers (Special Instructions)

{
    "Content-Type": "application/json",    # What format you're sending
    "Accept": "application/json",          # What format you want back
    "Authorization": "Bearer your-token",  # Your credentials
    "User-Agent": "MyApp/1.0"             # Identify your application
}

# Response (What you get back)

{
    "status_code": 200,                    # Success/failure indicator
    "data": {"temperature": 72, "sunny": True},  # The actual information
    "message": "Success"                   # Human-readable status
}

# GET Request:
# https://api.example.com/posts?userId=1&limit=5   ← Data in URL

# POST Request:
# URL: https://api.example.com/posts               ← Clean URL
# Body: {"title": "New Post", "userId": 1}         ← Data in body


# https://api.example.com/posts?userId=1&limit=5&sort=date
#                             ↑
#                       Query parameters start here


# Base URL
base_url = "https://api.example.com/posts"

# Parameters you want to send
params = {
    "userId": 1,
    "limit": 5,
    "sort": "date"
}

# Python builds this final URL:
# https://api.example.com/posts?userId=1&limit=5&sort=date