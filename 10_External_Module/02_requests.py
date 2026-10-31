import requests

url = requests.get('https://api.github.com/users/faizan') # 4

with open("codewithharry.txt", "w") as f:
    f.write(url.text)


# responce = requests.get(url)

# if responce.status_code == 200:
#     data = responce.json() # parse the JSON responce
#     print(data["name"])
# else:
#     print(f"Error: {responce.status_code}")

# Request library simplifies making HTTP requests this is essential for interacting wiht web
# APIs (Application Programming Interfaces)

# MAking a POST request (for sending data to an API)
# data  {"key": "value"}

# responce = requests.post(ur;, json=data) # sends data as JSON

# other HTTP methods: put(), delete(), etc
