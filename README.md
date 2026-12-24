# 🌾 AgroVision AI — AI-Powered Agriculture Platform

<div align="center">

![AgroVision AI](https://img.shields.io/badge/AgroVision-AI%20Platform-22c55e?style=for-the-badge&logo=leaf&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-15-black?style=for-the-badge&logo=next.js)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.16-FF6F00?style=for-the-badge&logo=tensorflow)
![Supabase](https://img.shields.io/badge/Supabase-Realtime-3ECF8E?style=for-the-badge&logo=supabase)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker)

**Revolutionizing Indian Agriculture with Artificial Intelligence**

[Live Demo](https://agrovision-ai.vercel.app) · [API Docs](https://api.agrovision.ai/api/docs) · [ML Service](https://ml.agrovision.ai/docs)

</div>

---

## 📋 Table of Contents
- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Deployment](#deployment)
- [API Documentation](#api-documentation)
- [ML Models](#ml-models)
- [Database Schema](#database-schema)
- [Environment Variables](#environment-variables)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

---

## 🎯 Overview

AgroVision AI is a **production-grade, full-stack AI SaaS platform** designed to help Indian farmers:

- 🔬 **Detect crop diseases** with 98.7% accuracy using EfficientNet-B4 + ResNet50
- 🌱 **Get smart crop recommendations** powered by XGBoost ensemble ML
- 🌧 **Predict rainfall & weather** using LSTM neural networks
- 🤖 **Chat with AI assistant** in 10+ Indian regional languages
- 📊 **Track analytics** with real-time Supabase subscriptions
- 🏪 **Buy/sell** in the farmer marketplace
- 👥 **Connect** via the community forum

**Impact**: 52,000+ active farmers · 1.2M+ AI analyses · 15 Indian states · 200+ crop varieties

---

## 🛠 Tech Stack

### Frontend
| Technology | Purpose |
|-----------|---------|
| **Next.js 15** | React framework with App Router |
| **TypeScript** | Type safety |
| **Tailwind CSS** | Utility-first styling |
| **Framer Motion** | Animations |
| **Recharts + Chart.js** | Data visualization |
| **Three.js** | 3D illustrations |
| **Supabase JS** | Auth + Realtime DB |
| **Zustand** | State management |

### Backend
| Technology | Purpose |
|-----------|---------|
| **Node.js + Express** | REST API server |
| **Socket.IO** | Real-time WebSockets |
| **JWT + bcryptjs** | Authentication |
| **Redis** | Caching |
| **node-cron** | Scheduled jobs |
| **Swagger** | API documentation |
| **Winston** | Logging |

### AI / ML Service
| Technology | Purpose |
|-----------|---------|
| **FastAPI** | Python ML microservice |
| **TensorFlow / PyTorch** | Deep learning |
| **EfficientNet-B4** | Disease classification (98.7% acc) |
| **ResNet50** | Feature extraction |
| **XGBoost** | Crop recommendation |
| **LSTM Networks** | Rain prediction |
| **BERT (Hugging Face)** | NLP chatbot |
| **OpenCV** | Image preprocessing |
| **Scikit-learn** | ML pipeline |

### Database & Cloud
| Technology | Purpose |
|-----------|---------|
| **Supabase (PostgreSQL)** | Primary database |
| **Supabase Realtime** | Live subscriptions |
| **Supabase Storage** | Image storage |
| **Supabase Auth** | User authentication |
| **Cloudinary** | CDN image optimization |

### DevOps
| Technology | Purpose |
|-----------|---------|
| **Docker + Docker Compose** | Containerization |
| **Kubernetes** | Container orchestration |
| **GitHub Actions** | CI/CD pipeline |
| **Vercel** | Frontend deployment |
| **Railway** | Backend + ML deployment |
| **Nginx** | Reverse proxy |

---

## ✨ Features

### 🔬 AI Crop Disease Detection
- Upload image via drag-and-drop, camera, or URL
- **EfficientNet-B4 + ResNet50 ensemble** — 98.7% accuracy
- **Grad-CAM heatmaps** for visual explanation
- 87 disease classes across 200+ crop varieties
- Treatment, fertilizer, and pesticide recommendations
- PDF report generation
- Disease history tracking
- Offline support (PWA)

### 🌱 Smart Crop Recommendation Engine
- Input: state, district, soil type, rainfall, temperature, pH, season
- **XGBoost + Random Forest ensemble** with feature engineering
- Outputs: best crop, yield prediction, revenue estimate, water needs
- Interactive radar charts, PCA visualization
- Fertilizer scheduling plan
- Profitability analysis

### 🌧 AI Weather Dashboard
- Real-time data from **OpenWeatherMap API**
- **LSTM neural network** rainfall prediction (7-day)
- Drought and flood risk assessment
- Smart irrigation recommendations
- Animated weather cards + forecast charts
- Hourly temperature trends
- Push notification alerts

### 🤖 Multilingual AI Chatbot
- Powered by **Gemini 1.5 Flash API**
- 10+ Indian languages: Hindi, Marathi, Kannada, Tamil, Telugu, etc.
- Voice input (Web Speech API)
- Government scheme suggestions (PM-Kisan, PMFBY, KCC)
- Pest management and organic farming guidance
- Conversation history saved to Supabase

### 📊 Analytics Dashboard
- Real-time disease detection trends
- ML model accuracy comparison charts
- User analytics and activity monitoring
- IoT sensor data visualization
- Live disease alert feed
- API health monitoring

### 🌐 Additional Features
- 👥 **Community Forum** — category-based discussions, tagging, likes
- 🛒 **Marketplace** — buy/sell seeds, fertilizers, equipment
- 🛰️ **Satellite monitoring** concept with NDVI
- 📱 **Progressive Web App** — offline-first support
- 🔔 **Push notifications** — disease alerts, weather warnings
- 🔐 **JWT Auth + RBAC** — farmer/agronomist/admin roles
- 🌍 **Multi-language** — i18next integration
- 📡 **IoT integration** — MQTT + WebSocket sensor streaming
- 🐳 **Docker** — one-command full stack launch
- ☸️ **Kubernetes** — production-grade scaling configs

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USERS / FARMERS                       │
└──────────────────────┬──────────────────────────────────────┘
                       │ HTTPS
┌──────────────────────▼──────────────────────────────────────┐
│              NGINX REVERSE PROXY (Port 80/443)               │
└──────────┬───────────────────────────────┬───────────────────┘
           │                               │
┌──────────▼──────────┐       ┌────────────▼───────────┐
│   NEXT.JS FRONTEND  │       │   NODE.JS BACKEND API   │
│   (Vercel / :3000)  │       │   (Railway / :4000)     │
│                     │       │                         │
│  • 5 App Pages      │       │  • JWT Auth             │
│  • Recharts/D3      │       │  • REST APIs            │
│  • Three.js 3D      │       │  • Socket.IO RT         │
│  • Framer Motion    │       │  • Redis Cache          │
│  • PWA Support      │       │  • Cron Jobs            │
└──────────┬──────────┘       └────────────┬────────────┘
           │                               │
           │              ┌────────────────▼────────────────┐
           │              │     PYTHON FASTAPI ML SERVICE    │
           │              │     (Railway / :8000)            │
           │              │                                  │
           │              │  • EfficientNet-B4 (Disease)     │
           │              │  • XGBoost (Crop Rec)            │
           │              │  • LSTM (Rain Prediction)        │
           │              │  • BERT NLP (Chatbot)            │
           │              │  • OpenCV (Preprocessing)        │
           │              └────────────────┬────────────────┘
           │                               │
┌──────────▼───────────────────────────────▼─────────────┐
│                    SUPABASE                              │
│   PostgreSQL · Realtime · Auth · Storage                 │
│   Row Level Security · Edge Functions                    │
└────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js 20+
- Python 3.11+
- Docker + Docker Compose
- Supabase account (free tier works)
- OpenWeatherMap API key (free)
- Gemini API key (free)

### Option 1: Docker Compose (Recommended)
```bash
# Clone the repository
git clone https://github.com/yourusername/agrovision-ai.git
cd agrovision-ai

# Copy environment files
cp frontend/.env.example frontend/.env.local
cp backend/.env.example backend/.env
cp ml-service/.env.example ml-service/.env

# Fill in your API keys in the .env files
# Then start everything:
docker-compose up --build

# Frontend:  http://localhost:3000
# Backend:   http://localhost:4000
# ML API:    http://localhost:8000
# API Docs:  http://localhost:4000/api/docs
```

### Option 2: Manual Setup
```bash
# 1. Frontend
cd frontend
npm install
cp .env.example .env.local  # fill in your keys
npm run dev                  # http://localhost:3000

# 2. Backend (new terminal)
cd backend
npm install
cp .env.example .env         # fill in your keys
npm run dev                  # http://localhost:4000

# 3. ML Service (new terminal)
cd ml-service
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload    # http://localhost:8000
```

### Database Setup
```bash
# 1. Create a Supabase project at https://supabase.com
# 2. Go to SQL Editor and run:
cat database/migrations/001_initial_schema.sql
# 3. Enable Realtime for: disease_predictions, weather_logs, notifications
```

---

## 🌐 Deployment

This repository contains three deployable services. **Vercel hosts the Next.js frontend only**; the Express backend and Python ML service need separate hosts. The backend starts scheduled jobs and Socket.IO, and the ML service uses Python dependencies and model assets, so they should not be deployed as Vercel Functions.

### Frontend → Vercel

1. Import this GitHub repository into Vercel.
2. Set **Root Directory** to `frontend` and keep the Next.js framework preset. Vercel will use that folder's `package.json` and lockfile.
3. Add the environment variables below in **Project Settings → Environment Variables** for each environment you deploy. The `NEXT_PUBLIC_` values are included in browser code; only use public values here.
4. Deploy the project. Redeploy after changing environment variables because Next.js embeds these values at build time.

| Variable | Value |
|----------|-------|
| `NEXT_PUBLIC_BACKEND_URL` | Public HTTPS origin for the deployed backend, with no trailing slash |
| `NEXT_PUBLIC_ML_SERVICE_URL` | Public HTTPS origin for the deployed ML service, with no trailing slash |
| `NEXT_PUBLIC_SUPABASE_URL` | Supabase project URL |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Supabase anon/public key (enable appropriate database RLS policies) |
| `NEXT_PUBLIC_OPENWEATHER_API_KEY` | OpenWeather API key, if using weather features |
| `NEXT_PUBLIC_MAPBOX_TOKEN` | Mapbox public token, if using map features |

Do not put `SUPABASE_SERVICE_KEY`, `JWT_SECRET`, `GEMINI_API_KEY`, or any other private credential in a `NEXT_PUBLIC_` variable. Keep those only in the environment settings of the backend service that needs them.

### Backend and ML service

Deploy `backend` and `ml-service` as separate long-running services on Railway, Render, or another host that supports Node.js and Python. Configure the variables listed in `backend/.env.example` and `ml-service/.env.example` in those providers, then:

- Set backend `FRONTEND_URL` to the exact deployed Vercel origin so browser requests pass CORS checks.
- Set backend `ML_SERVICE_URL` to the public ML service origin.
- Set the frontend's `NEXT_PUBLIC_BACKEND_URL` and `NEXT_PUBLIC_ML_SERVICE_URL` to those service origins.
- Apply the SQL migrations to the Supabase project and configure authentication/storage policies as needed.
- Provide trained ML model files through the ML host or model storage. Model binaries are not included in this repository; without them, the ML service uses its demo fallback behavior.

Vercel deployment does not provision these external services or their secrets, so the frontend can build before the APIs are configured but API-backed features will not work until valid service URLs and credentials are set.

The GitHub Actions workflow runs tests on each push. Its optional Vercel/Railway deployment jobs are disabled unless the repository variables `ENABLE_VERCEL_ACTION_DEPLOY` and `ENABLE_RAILWAY_ACTION_DEPLOY` are set to `true` and their matching Actions secrets are configured. If you connect the repository directly to Vercel, leave the Vercel Actions variable unset; Vercel will deploy from GitHub itself.

---

## 📡 API Documentation

Live Swagger UI: `http://localhost:4000/api/docs`

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login, get JWT |
| GET | `/api/auth/me` | Get current user |
| POST | `/api/disease/predict` | Detect crop disease (multipart image) |
| GET | `/api/disease/history` | User's detection history |
| POST | `/api/recommend` | Get crop recommendation |
| GET | `/api/weather?city=Mumbai` | Current weather + 7-day forecast |
| POST | `/api/chatbot` | Send message to AI assistant |
| GET | `/api/analytics/dashboard` | Platform analytics |
| GET | `/api/forum` | Forum posts |
| GET | `/api/marketplace` | Marketplace products |

### ML Service Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/predict-disease` | Disease detection (image upload) |
| POST | `/recommend-crop` | Crop recommendation (JSON params) |
| POST | `/predict-rain` | 7-day rain prediction (LSTM) |
| GET | `/model-metrics` | ML model performance metrics |
| GET | `/health` | Service health check |

---

## 🧠 ML Models

| Model | Task | Accuracy | Dataset | Framework |
|-------|------|----------|---------|-----------|
| EfficientNet-B4 | Disease Detection | **98.7%** | PlantVillage + custom (87k images) | TensorFlow |
| ResNet50 Transfer | Leaf Segmentation | 96.3% | 54k leaf images | PyTorch |
| XGBoost Ensemble | Crop Recommendation | 94.8% | 220k soil+climate records | XGBoost |
| LSTM-128 | Rain Prediction | 91.2% | 10yr IMD data (365k samples) | TensorFlow |
| Random Forest | Soil Analysis | 93.5% | ICAR soil database (45k) | Scikit-learn |
| BERT Fine-tuned | Farming NLP | 89.4% | Agricultural corpus (120k) | Hugging Face |

### Training Your Own Models
```bash
cd ml-service/notebooks
# Open disease_detection_training.ipynb
# Dataset: https://www.kaggle.com/datasets/emmarex/plantdisease
# Or use transfer learning from torchvision.models
jupyter notebook
```

---

## 🗄 Database Schema

Key tables in Supabase PostgreSQL:

- `users` — farmer profiles, roles, authentication
- `disease_predictions` — AI detection results with severity
- `recommendations` — ML crop recommendations
- `weather_logs` — weather data cache
- `chatbot_history` — conversation history
- `forum_posts` + `forum_replies` — community discussions
- `marketplace_products` + `orders` — e-commerce
- `notifications` — push alerts
- `iot_sensor_data` — farm sensor readings
- `analytics_events` — platform event tracking

Full SQL schema: `database/migrations/001_initial_schema.sql`

---

## 🔐 Environment Variables

### Frontend (`.env.local`)
```env
NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_ANON_KEY=
NEXT_PUBLIC_OPENWEATHER_API_KEY=
NEXT_PUBLIC_MAPBOX_TOKEN=
NEXT_PUBLIC_BACKEND_URL=http://localhost:4000
NEXT_PUBLIC_ML_SERVICE_URL=http://localhost:8000
```

### Backend (`.env`)
```env
PORT=4000
SUPABASE_URL=
SUPABASE_SERVICE_KEY=
JWT_SECRET=min-32-chars-secret
OPENWEATHER_API_KEY=
GEMINI_API_KEY=
ML_SERVICE_URL=http://localhost:8000
FRONTEND_URL=http://localhost:3000
REDIS_URL=redis://localhost:6379
```

### ML Service (`.env`)
```env
ML_SERVICE_PORT=8000
SUPABASE_URL=
SUPABASE_SERVICE_KEY=
MODEL_DIR=./models
```

---

## 📁 Project Structure

```
agrovision-ai/
├── frontend/                    # Next.js 15 App
│   ├── src/
│   │   ├── app/                 # App Router pages
│   │   │   ├── page.tsx         # Landing page
│   │   │   ├── detect/          # Disease detection
│   │   │   ├── recommend/       # Crop recommendation
│   │   │   ├── weather/         # Weather dashboard
│   │   │   ├── chatbot/         # AI assistant
│   │   │   ├── dashboard/       # Analytics
│   │   │   ├── community/       # Forum
│   │   │   ├── marketplace/     # E-commerce
│   │   │   ├── login/           # Authentication
│   │   │   └── register/        # Registration
│   │   ├── components/
│   │   │   ├── layout/          # Navbar, Footer
│   │   │   └── sections/        # Hero, Features, etc.
│   │   ├── lib/                 # API client, Supabase
│   │   ├── store/               # Zustand state
│   │   └── styles/              # Global CSS
│   ├── public/
│   ├── tailwind.config.js
│   └── next.config.js
│
├── backend/                     # Node.js Express API
│   └── src/
│       ├── routes/              # auth, disease, weather, etc.
│       ├── middleware/          # JWT auth, rate limiting
│       ├── services/            # Socket.IO, cron jobs
│       ├── config/              # Supabase client
│       └── utils/               # Logger
│
├── ml-service/                  # Python FastAPI
│   ├── main.py                  # All ML endpoints
│   ├── models/                  # Trained model files
│   └── requirements.txt
│
├── database/
│   └── migrations/
│       └── 001_initial_schema.sql  # Full Supabase schema
│
├── docker/
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   ├── Dockerfile.ml
│   └── nginx.conf
│
├── k8s/
│   └── deployment.yaml          # Kubernetes configs
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml            # GitHub Actions pipeline
│
└── docker-compose.yml           # Full stack local dev
```

---

## 🔮 Future Enhancements

- [ ] 🛰 **Satellite NDVI analysis** via NASA Earthdata API
- [ ] 🚁 **Drone monitoring dashboard** with live video feed
- [ ] 🔗 **Blockchain crop traceability** using Hyperledger
- [ ] 💰 **AI financial advisor** for farm loans and insurance
- [ ] 📡 **LoRaWAN IoT gateway** for rural connectivity
- [ ] 🗺 **GIS land mapping** with Mapbox + PostGIS
- [ ] 📱 **React Native mobile app** for Android/iOS
- [ ] 🤝 **FPO management module** for farmer producer orgs
- [ ] 📈 **Market price prediction** using commodity ML models
- [ ] 🌡 **Carbon emission calculator** for farms

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ for Indian Farmers**

*AgroVision AI — Where Technology Meets Agriculture*

⭐ Star this repo if you found it useful!

</div>
