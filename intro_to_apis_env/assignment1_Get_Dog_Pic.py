import requests

def get_random_dog():
    """
    Get a random dog picture and print it to the terminal
    
    API Endpoint: https://dog.ceo/api/breeds/image/random
    Look at the documentation to see the response format!
    """
    # YOUR CODE HERE
    # 1. Make a GET request to the API
    # 2. Get the JSON response  
    # 3. Print the image URL
    url = "https://dog.ceo/api/breeds/image/random"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print(data['message'])

# Test your function
get_random_dog()