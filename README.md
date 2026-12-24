# CropCheck

CropCheck is a small FastAPI app with a static HTML interface for crop-leaf disease predictions and cautious remedy suggestions.

## Run locally

1. Use Python 3.11 and install `requirements.txt`.
2. Copy `.env.example` to `.env` and set `HF_REPO` to the Hugging Face model repository containing `best_model.keras` and `classes.json`.
3. Optionally set `GEMINI_API_KEY` to enable remedy suggestions.
4. Start the API:

   ```powershell
   python -m uvicorn main:app --reload
   ```

Open `http://127.0.0.1:8000`. API docs are at `/docs`.

## Deploy the showcase

The HTML frontend can be deployed to Vercel as a static site. The Python API loads TensorFlow and the model at startup, so host the API separately (for example, as a Render Web Service); do not package the TensorFlow API as a Vercel Function.

### 1. Deploy the API

- Create a Python Web Service from this repository.
- Set the build command to `pip install -r requirements.txt`.
- Set the start command to `uvicorn main:app --host 0.0.0.0 --port $PORT`.
- Set `HF_REPO` to the Hugging Face repository containing `best_model.keras` and `classes.json`.
- Set `GEMINI_API_KEY` if remedy suggestions should work.
- Set `CORS_ORIGINS` to the Vercel site origin, such as `https://your-project.vercel.app`.

The model files and credentials are not stored in Git. The service downloads the model from Hugging Face when it starts.

### 2. Deploy the frontend

- Import this repository into Vercel and set **Root Directory** to `frontend`.
- Set the `CROP_API_URL` environment variable to the deployed API's HTTPS origin (no trailing slash).
- Vercel uses `npm run build` and publishes `dist/`; the build writes `CROP_API_URL` into the static `config.js`.
- Redeploy after changing `CROP_API_URL`.

The frontend build is static and can be previewed without model/API credentials, but prediction and remedy requests require the API service to be deployed and reachable.

## Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| `HF_REPO` | Yes for API | Hugging Face model repository ID |
| `GEMINI_API_KEY` | Optional | Enables remedy suggestions |
| `CORS_ORIGINS` | For split hosting | Comma-separated allowed frontend origins |
| `CROP_API_URL` | For Vercel | Public HTTPS origin of the API |

Never commit `.env` or private API keys.
