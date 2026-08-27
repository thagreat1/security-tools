import json
import urllib.parse
import os

pickup_data = {
    "latitude": 34.181800,
    "longitude": -118.375600,
    "addressLine1": "6100 Willowcrest Ave",
    "addressLine2": "North Hollywood, CA"
}

drop_data = [{
    "latitude": 34.059700,
    "longitude": -118.277800,
    "addressLine1": "2065 W 6th St",
    "addressLine2": "Los Angeles, CA"
}]

params = {
    "action": "setPickup",
    "pickup": json.dumps(pickup_data),
    "drop": json.dumps(drop_data)
}

base_url = "https://m.uber.com/looking"
deep_link = f"{base_url}?{urllib.parse.urlencode(params)}"

print("\n--- GENERATED DEEP LINK ---")
print(deep_link)
print("---------------------------\n")

# Open directly in the Uber app or browser
os.system(f'am start -a android.intent.action.VIEW -d "{deep_link}"')
