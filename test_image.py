
import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

API_KEY = os.getenv("CARIMAGES_API_KEY", "").strip()

if not API_KEY:
    raise ValueError("API key not found in .env")

print("API key loaded:", bool(API_KEY))
print("Correct prefix:", API_KEY.startswith("ci_"))

url = "https://carimagesapi.com/image"

params = {
    "make": "BMW",
    "model": "3 Series",
    "year": 2022,
    "width": 800,
    "key": API_KEY
}

try:
    print("\nContacting CarImages API...")

    response = requests.get(
        url,
        params=params,
        timeout=(10, 60),
        allow_redirects=False
    )

    print("Status:", response.status_code)

    if response.status_code == 302:
        image_url = response.headers.get("Location")

        if not image_url:
            print("Redirect received, but image URL is missing.")
        else:
            print("Downloading image...")

            image_response = requests.get(
                image_url,
                timeout=(10, 60)
            )
            image_response.raise_for_status()

            with open("bmw_3_series.webp", "wb") as f:
                f.write(image_response.content)

            print("SUCCESS: Image saved!")

    elif response.status_code == 200:
        if "image" in response.headers.get("Content-Type", ""):
            with open("bmw_3_series.webp", "wb") as f:
                f.write(response.content)

            print("SUCCESS: Image saved!")
        else:
            print("Response:", response.text[:500])

    else:
        print("API Error:", response.text[:500])

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
