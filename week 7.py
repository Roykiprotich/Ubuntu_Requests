import os
import requests
from urllib.parse import urlparse

# Directory to save images
SAVE_DIR = "downloaded_images"

# Create directory if it doesn't exist
os.makedirs(SAVE_DIR, exist_ok=True)

# Function to fetch and save an image
def fetch_image(image_url):
    try:
        # Send GET request
        response = requests.get(image_url)
        # Raise HTTPError if status code is not 200
        response.raise_for_status()
        
        # Extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)
        # If URL has no filename, generate one
        if not filename:
            filename = "image_" + str(hash(image_url)) + ".jpg"
        
        # Full path to save the image
        filepath = os.path.join(SAVE_DIR, filename)
        
        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"Image saved successfully: {filepath}")
    
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"Error fetching the image: {req_err}")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Example usage
if __name__ == "__main__":
    urls = [
        "https://example.com/sample-image.jpg",
        "https://example.com/another-image.png"
    ]
    
    for url in urls:
        fetch_image(url)
