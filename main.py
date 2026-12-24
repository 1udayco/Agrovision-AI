import io, json, os
import logging
from pathlib import Path

import numpy as np
import tensorflow as tf
from dotenv import load_dotenv
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from google.genai.errors import APIError
from huggingface_hub import hf_hub_download
from google import genai
from google.genai import types
from PIL import Image
from pydantic import BaseModel, Field

load_dotenv()                      # reads the .env file
REPO = os.environ["HF_REPO"]
logger = logging.getLogger(__name__)


class RemedyRequest(BaseModel):
    disease: str = Field(min_length=1, max_length=200)
    confidence: float = Field(ge=0, le=100)


class RemedyResponse(BaseModel):
    assessment: str
    actions: list[str]
    prevention: list[str]
    caution: str

print("Downloading model (first time only)...")
model = tf.keras.models.load_model(
    hf_hub_download(REPO, "best_model.keras"), compile=False)
with open(hf_hub_download(REPO, "classes.json")) as f:
    classes = json.load(f)

app = FastAPI(title="Crop Disease API")
allowed_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:3000,http://127.0.0.1:8000",
    ).split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).parent / "frontend" / "index.html")


@app.get("/config.js", include_in_schema=False)
def frontend_config():
    return FileResponse(
        Path(__file__).parent / "frontend" / "config.js",
        media_type="application/javascript",
    )


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    try:
        image = Image.open(io.BytesIO(file.file.read())).convert("RGB")
    except Exception:
        raise HTTPException(400, "Please upload a valid image")
    x = tf.image.resize(np.array(image), (224, 224))   # 0-255, as in training
    probs = model.predict(x[None], verbose=0)[0]
    return [{"disease": classes[i], "confidence": round(float(probs[i]) * 100, 2)}
            for i in probs.argsort()[::-1][:3]]


@app.post("/remedies", response_model=RemedyResponse)
def suggest_remedies(request: RemedyRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(503, "Gemini suggestions are not configured.")

    client = genai.Client(api_key=api_key)
    prompt = (
        "Give cautious, practical plant-care suggestions for a crop disease classifier result. "
        "The classifier label is unverified and its confidence is not calibrated; do not present "
        "it as a confirmed diagnosis. If the label is ambiguous, unfamiliar, or the confidence "
        "is low, say so in assessment and recommend confirmation by a local agricultural expert. "
        "Provide only low-risk immediate actions and prevention advice. Do not recommend pesticide "
        "products, chemical dosages, or mixing chemicals. In caution, say to follow local agricultural "
        "guidance and product labels, and consult an extension officer for severe symptoms. "
        "Return concise, plain-language content.\n\n"
        f"Classifier label: {request.disease}\n"
        f"Classifier confidence: {request.confidence:.2f}%"
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=RemedyResponse,
                temperature=0.2,
            ),
        )
        if response.parsed is None:
            raise ValueError("Gemini returned no structured remedy suggestions.")
        return response.parsed
    except APIError as exc:
        logger.warning("Gemini rejected the remedy request (HTTP %s).", exc.code)
        raise HTTPException(
            502,
            f"Gemini request failed (HTTP {exc.code}). Check GEMINI_API_KEY and API access.",
        ) from exc
    except ValueError as exc:
        logger.error("Gemini returned invalid remedy data: %s", exc)
        raise HTTPException(502, "Gemini returned invalid remedy suggestions.") from exc
