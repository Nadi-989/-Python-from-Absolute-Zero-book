"""Chapter 14: Modules and pip — Standing on Shoulders
14.5 pip: The Other Half a Million Packages

Example from "Python from Absolute Zero".
This example needs the internet and the requests package:
    python -m pip install requests
"""

import requests

response = requests.get("https://api.github.com/users/python")
data = response.json()      # the response is JSON... which you know!
print(data["name"], "-", data["public_repos"], "public repos")
