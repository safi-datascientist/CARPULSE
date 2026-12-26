import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CARSXE_API_KEY")

BASE_URL = "https://api.carsxe.com"


def get_car_specs(vin):
    url = f"{BASE_URL}/specs"

    params = {
        "key": API_KEY,
        "vin": vin
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    return response.json()


# Example BMW VIN from CarsXE documentation
data = get_car_specs("WBAFR7C57CC811956")

print(data)