# 🌍 Voyager — IBM AI Travel Planner Agent

> **AI-powered travel planning using IBM Watsonx.ai & IBM Granite models**
> Built for IBM hackathons, production deployments, and real-world travel planning.

[![IBM Watsonx.ai](https://img.shields.io/badge/IBM-Watsonx.ai-054ADA?logo=ibm)](https://www.ibm.com/watsonx)
[![IBM Granite](https://img.shields.io/badge/IBM-Granite%20Model-1F70C1?logo=ibm)](https://www.ibm.com/granite)
[![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)](https://flask.palletsprojects.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap)](https://getbootstrap.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python)](https://python.org)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 **AI Chat** | IBM Granite-powered conversational travel planner |
| 🗺️ **Itinerary Generator** | Day-by-day personalized trip plans |
| 💰 **Budget Calculator** | Detailed cost breakdowns by category |
| 🧭 **Destination Explorer** | Browse 6+ featured destinations with AI guides |
| 🌤️ **Weather Insights** | Seasonal weather info and best times to visit |
| 🛡️ **Safety Tips** | Travel advisories, scam warnings, cultural etiquette |
| 🌙 **Dark Mode** | System-aware theme toggle |
| 📱 **Mobile Responsive** | Bootstrap 5 grid, works on all devices |
| 💾 **Session Storage** | Save trips within browser session |
| 🚀 **Production Ready** | Gunicorn WSGI, scalable modular architecture |

---

## 🏗️ Project Structure

```
Travel Planner Agent/
├── app.py                    # Flask application entry point
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (secrets)
├── .env.example              # Template for environment setup
│
├── modules/                  # Modular backend components
│   ├── __init__.py
│   ├── agent_instructions.py # AGENT_INSTRUCTIONS — customize AI behavior
│   ├── watsonx_client.py     # IBM Watsonx.ai / Granite client
│   └── sample_data.py        # Destination data, itineraries, tips
│
├── templates/                # Jinja2 HTML templates
│   ├── base.html             # Navbar, footer, scripts layout
│   ├── index.html            # Hero + Chat interface (main page)
│   ├── dashboard.html        # Trip dashboard & stats
│   ├── itinerary.html        # Itinerary planner
│   ├── budget.html           # Budget tracker & calculator
│   ├── explore.html          # Destination explorer grid
│   └── destination.html      # Single destination detail
│
└── static/
    ├── css/
    │   └── main.css          # All styles, dark mode, animations
    └── js/
        ├── main.js           # Theme, toasts, scroll animations
        ├── chat.js           # Chat interface & AI communication
        ├── itinerary.js      # Itinerary form & display
        ├── budget.js         # Budget calculator
        └── explore.js        # Filter & AI guide modal
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- IBM Cloud account (free at [cloud.ibm.com](https://cloud.ibm.com))
- IBM Watsonx.ai project

### 1. Clone and Install

```bash
git clone https://github.com/your-org/travel-planner-agent
cd travel-planner-agent
pip install -r requirements.txt
```

### 2. Configure IBM Credentials

Copy the example env file:
```bash
cp .env.example .env
```

Edit `.env` with your credentials:
```env
IBM_API_KEY=your_ibm_cloud_api_key_here
WATSONX_PROJECT_ID=your_watsonx_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
GRANITE_MODEL_ID=ibm/granite-3-3-8b-instruct
FLASK_SECRET_KEY=your-random-secret-key
```

### 3. Run the Application

```bash
python app.py
```

Open: **http://localhost:5000**

---

## 🔑 Getting IBM Cloud Credentials

### Step 1 — IBM Cloud API Key
1. Sign up free at [cloud.ibm.com](https://cloud.ibm.com)
2. Go to **Manage → Access (IAM) → API Keys**
3. Click **Create an IBM Cloud API key**
4. Copy the key → paste into `IBM_API_KEY` in `.env`

### Step 2 — Watsonx.ai Project
1. Navigate to [watsonx.ai](https://dataplatform.cloud.ibm.com/wx/home)
2. Click **New project** (or open existing)
3. Go to **Manage → General** tab
4. Copy the **Project ID** → paste into `WATSONX_PROJECT_ID` in `.env`

### Step 3 — Associate Watsonx Service
1. In your project, go to **Manage → Services & integrations**
2. Click **Associate service** → select **Watson Machine Learning**
3. Create a new WML instance if needed (Lite tier is free)

### Step 4 — Choose Your Granite Model
| Model | Best For |
|---|---|
| `ibm/granite-3-3-8b-instruct` | **Recommended** — best balance |
| `ibm/granite-3-2-8b-instruct` | Fast, efficient |
| `ibm/granite-3-2-2b-instruct` | Lite tier friendly |

---

## ⚙️ Customizing the AI Agent

Edit [`modules/agent_instructions.py`](modules/agent_instructions.py) to customize:

```python
# Agent personality
AGENT_NAME = "Voyager"
TONE_INSTRUCTIONS = "Be warm, enthusiastic, and encouraging..."

# Travel specialization
SPECIALIZATION_INSTRUCTIONS = "You specialize in budget travel, adventure..."

# Safety rules
SAFETY_RULES = "Always include travel advisories..."

# Budget tiers
BUDGET_TIERS = {
    "budget": { "daily_range": "$20-60/day", ... },
    "luxury": { "daily_range": "$200+/day", ... },
}

# Regional expertise
REGIONAL_EXPERTISE = {
    "Southeast Asia": { "tips": "...", "avg_budget": "$30-80/day" },
}
```

---

## 🌐 IBM Cloud Lite Deployment

### Option A — IBM Code Engine (Recommended)

```bash
# Install IBM Cloud CLI
curl -fsSL https://clis.cloud.ibm.com/install/linux | sh

# Login
ibmcloud login --apikey $IBM_API_KEY -r us-south

# Target Code Engine project
ibmcloud ce project create --name travel-planner
ibmcloud ce project select --name travel-planner

# Deploy from local source
ibmcloud ce app create \
  --name voyager-travel-agent \
  --image us.icr.io/namespace/voyager:latest \
  --registry-secret icr-secret \
  --env IBM_API_KEY=$IBM_API_KEY \
  --env WATSONX_PROJECT_ID=$WATSONX_PROJECT_ID \
  --env WATSONX_URL=https://us-south.ml.cloud.ibm.com \
  --env GRANITE_MODEL_ID=ibm/granite-3-3-8b-instruct \
  --env FLASK_SECRET_KEY=$(openssl rand -hex 32) \
  --min-scale 1 --max-scale 5 \
  --cpu 0.5 --memory 1G
```

### Option B — Docker Container

```bash
# Build
docker build -t voyager-travel-agent .

# Run locally with .env
docker run -p 5000:5000 --env-file .env voyager-travel-agent

# Push to IBM Container Registry
ibmcloud cr login
docker tag voyager-travel-agent us.icr.io/your-namespace/voyager:latest
docker push us.icr.io/your-namespace/voyager:latest
```

### Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "--timeout", "120", "app:app"]
```

### Option C — Gunicorn (Production)

```bash
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 --access-logfile - app:app
```

---

## 🔌 API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat` | Send message to IBM Granite |
| `POST` | `/api/generate-itinerary` | Generate day-by-day itinerary |
| `POST` | `/api/generate-budget` | Generate budget breakdown |
| `GET`  | `/api/destination-guide/<name>` | Get AI destination guide |
| `GET`  | `/api/destinations` | List featured destinations |
| `GET`  | `/api/weather/<id>` | Get weather for destination |
| `GET`  | `/api/trips` | Get saved trips (session) |
| `POST` | `/api/trips` | Save a trip |
| `DELETE` | `/api/trips/<id>` | Delete a trip |
| `GET`  | `/api/status` | App + Watsonx.ai status |
| `DELETE` | `/api/conversation` | Clear chat history |

---

## 📦 Chat API Example

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Plan a 7-day trip to Japan for $2000",
    "context": {
      "destination": "Japan",
      "duration": "7",
      "budget": "$2000",
      "travel_type": "Solo Adventure"
    }
  }'
```

---

## 🧪 Running Tests

```bash
# Basic smoke test
python -c "from app import app; c = app.test_client(); r = c.get('/api/status'); print(r.get_json())"

# Test Watsonx.ai connection
python -c "
from modules.watsonx_client import WatsonxTravelClient
client = WatsonxTravelClient()
ok = client.initialize()
print('Connected:', ok, '|', client.status_message)
"
```

---

## 🛠️ Environment Variables Reference

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `IBM_API_KEY` | ✅ | — | IBM Cloud API Key |
| `WATSONX_PROJECT_ID` | ✅ | — | Watsonx.ai Project ID |
| `WATSONX_URL` | ✅ | `https://us-south.ml.cloud.ibm.com` | Regional endpoint |
| `GRANITE_MODEL_ID` | ✅ | `ibm/granite-3-3-8b-instruct` | Model ID |
| `FLASK_SECRET_KEY` | ✅ | — | Session encryption key |
| `FLASK_ENV` | ❌ | `development` | `development` or `production` |
| `FLASK_DEBUG` | ❌ | `True` | Enable debug mode |
| `APP_HOST` | ❌ | `0.0.0.0` | Server bind address |
| `APP_PORT` | ❌ | `5000` | Server port |
| `OPENWEATHER_API_KEY` | ❌ | — | OpenWeatherMap (optional) |
| `SESSION_TTL` | ❌ | `3600` | Session lifetime in seconds |

---

## 🌍 Supported IBM Cloud Regions

| Region | URL |
|--------|-----|
| US South (Dallas) | `https://us-south.ml.cloud.ibm.com` |
| EU Germany (Frankfurt) | `https://eu-de.ml.cloud.ibm.com` |
| EU UK (London) | `https://eu-gb.ml.cloud.ibm.com` |
| Japan (Tokyo) | `https://jp-tok.ml.cloud.ibm.com` |

---

## 📄 License

MIT License — See [LICENSE](LICENSE) for details.

---

## 🤝 Built With

- [IBM Watsonx.ai](https://www.ibm.com/watsonx) — Foundation model platform
- [IBM Granite](https://www.ibm.com/granite) — Enterprise AI models
- [Flask](https://flask.palletsprojects.com/) — Python web framework
- [Bootstrap 5](https://getbootstrap.com/) — UI component library
- [Marked.js](https://marked.js.org/) — Markdown rendering

---

> **Voyager** is built for IBM hackathons and is an example of IBM Watsonx.ai + Granite integration.
> For production use, ensure proper API key management and security practices.
