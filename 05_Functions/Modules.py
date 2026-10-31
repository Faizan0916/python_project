# two type of module in python:
# Build in Modules
# External Modules

import math
print(math.sqrt(5))


import mymodule
print(mymodule.greet("Alice"))

import os
import requests
r = requests.get("https://www.google.com")
print(r.text)