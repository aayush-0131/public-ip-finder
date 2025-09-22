import requests
import sys

# The API endpoint that returns the IP address in JSON format
API_URL = "https://api.ipify.org?format=json"

def find_public_ip():
    """
    Fetches and displays the public IP address from the ipify API.
    """
    try:
        # Make the API request with a 5-second timeout
        response = requests.get(API_URL, timeout=5)
        
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()
        
        # Parse the JSON response and extract the IP
        ip_address = response.json()["ip"]
        
        print("✅ Success!")
        print(f"🌍 Your Public IP Address is: {ip_address}")
        
    except requests.exceptions.RequestException as e:
        # Handle network errors (timeout, DNS, connection error, etc.)
        print(f"❌ Error: Could not fetch IP address.", file=sys.stderr)
        print(f"Please check your internet connection.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    find_public_ip()