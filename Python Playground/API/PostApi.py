import requests

def get_posts():
    # Define the valid API endpoint URL
    api_url = "https://jsonplaceholder.typicode.com/posts" # Example of a real API for testing

    data = {"name": "John", "age": 30}

    response = requests.post(api_url, json=data)

        # Check if the request was successful (status code 200)
    if response.status_code == 201:
            posts = response.json() # This will be a Python dictionary
            print(response.status_code)
            return posts,response.status_code


# Fetch the data
res = get_posts()
print(res)
