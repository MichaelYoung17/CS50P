## [Bitcoin Price Index](https://cs50.harvard.edu/python/psets/4/bitcoin/)

```python
import requests
import sys

API_KEY = ""  # omitted
API_URL = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"

# Validate single command-line argument
if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

# Grab the Bitcoin amount from the command line
try:
    btc_amount = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

# Prepare authorization header for API request
headers = {"Authorization": f"Bearer {API_KEY}"}

# Request current Bitcoin price in USD
try:
    response = requests.get(API_URL, headers=headers)
    response.raise_for_status()
    data = response.json()
    price = float(data["data"]["priceUsd"])
except (requests.RequestException, ValueError, KeyError):
    sys.exit("Error fetching Bitcoin price")

# Calculate and display total cost in USD
total = btc_amount * price
print(f"${total:,.4f}")
```
