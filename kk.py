from fastapi import FastAPI, HTTPException
import os
import requests
from fastapi.responses import Response
from dotenv import load_dotenv
from fastapi import Query
from schemas.user_input import UserInput
from schemas.prediction_response import PredictionResponse
from model.predict import predict_output, model, MODEL_VERSION

load_dotenv()

CARIMAGES_API_KEY = os.getenv("CARIMAGES_API_KEY", "").strip()
CARIMAGES_API_URL = "https://carimagesapi.com/image"
app = FastAPI(
    title="Car Price Prediction API",
    description="API for predicting used car prices",
    version=MODEL_VERSION
)



@app.get("/")
def home():
    return {
        "message": "Car Price Prediction API is running",
        "model_version": MODEL_VERSION
    }


@app.get("/health")
def health():

    if model is not None:
        return {
            "status": "healthy",
            "model_version": MODEL_VERSION
        }

    return {
        "status": "unhealthy",
        "model_version": MODEL_VERSION
    }



@app.get(
    "/posters",
    summary="Get Car Poster",
    description="Fetch a car poster using its make, model and manufacturing year."
)
def get_car_poster(
    make: str = Query(
        ...,
        description="Car manufacturer",
        examples={
            "BMW": {"summary": "BMW", "value": "BMW"},
            "Toyota": {"summary": "Toyota", "value": "Toyota"},
            "Honda": {"summary": "Honda", "value": "Honda"},
            "Suzuki": {"summary": "Suzuki", "value": "Suzuki"}
        }
    ),

    model_name: str = Query(
        ...,
        alias="model",
        description="Car model",
        examples={
            "BMW 3 Series": {
                "summary": "BMW 3 Series",
                "value": "3 Series"
            },
            "Toyota Corolla": {
                "summary": "Toyota Corolla",
                "value": "Corolla"
            },
            "Honda Civic": {
                "summary": "Honda Civic",
                "value": "Civic"
            },
            "Suzuki Alto": {
                "summary": "Suzuki Alto",
                "value": "Alto"
            }
        }
    ),

    year: int = Query(
        ...,
        ge=1900,
        le=2100,
        description="Manufacturing year",
        examples={
            "2022": {"summary": "2022 model", "value": 2022},
            "2023": {"summary": "2023 model", "value": 2023},
            "2024": {"summary": "2024 model", "value": 2024}
        }
    ),

    width: int = Query(
        800,
        ge=200,
        le=2000,
        description="Image width in pixels",
        examples={
            "Standard": {"summary": "Standard image", "value": 800},
            "HD": {"summary": "HD image", "value": 1200},
            "High Resolution": {
                "summary": "High resolution",
                "value": 1600
            }
        }
    )
):

    if not CARIMAGES_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="CarImages API key is missing"
        )

    params = {
        "make": make,
        "model": model_name,
        "year": year,
        "width": width,
        "key": CARIMAGES_API_KEY
    }

    try:
        response = requests.get(
            CARIMAGES_API_URL,
            params=params,
            timeout=(10, 60),
            allow_redirects=True
        )

        if response.status_code == 401:
            raise HTTPException(
                status_code=502,
                detail="CarImages API key is invalid or inactive"
            )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Car poster not found"
            )

        response.raise_for_status()

        content_type = response.headers.get(
            "Content-Type", ""
        ).split(";")[0].strip()

        # Return actual image bytes
        if content_type.startswith("image/"):
            return Response(
                content=response.content,
                media_type=content_type,
                headers={
                    "Content-Disposition": 'inline; filename="car_poster.webp"',
                    "Cache-Control": "public, max-age=3600"
                }
            )

        # Handle unexpected JSON/text responses
        raise HTTPException(
            status_code=502,
            detail=f"Unexpected response from CarImages API: {response.text[:300]}"
        )

    except HTTPException:
        raise

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="CarImages API request timed out"
        )

    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=502,
            detail=f"Image provider connection failed: {str(e)}"
        )
