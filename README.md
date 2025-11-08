# 📊 AppMetrics Sentinel

**A Sensor Tower-like platform for iOS/Android app research, metrics analysis, and market gap identification.**

Built with **FastAPI** backend and **Streamlit** frontend, featuring real-time metrics, ML-powered forecasting, sentiment analysis, and comprehensive market gap analysis.

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🚀 Features

### Core Capabilities

- **🔍 App Search & Discovery**
  - Search across iOS and Android platforms
  - Filter by category, ratings, downloads
  - Comprehensive app metadata

- **📈 Metrics Dashboard**
  - Downloads, revenue, ratings tracking
  - Retention rates and engagement metrics
  - Historical trend analysis
  - Interactive Plotly visualizations

- **🎯 Market Gap Analysis**
  - Identify underserved niches
  - Competition level assessment
  - Keyword opportunity detection
  - Feature gap identification
  - Opportunity scoring (0-100)

- **🔮 ML-Powered Forecasting**
  - Time series prediction using scikit-learn
  - 7-90 day forecasts with confidence intervals
  - Revenue and download projections
  - Trend detection and seasonality analysis

- **💬 Review Sentiment Analysis**
  - NLP-based sentiment classification
  - Positive/Negative/Neutral categorization
  - Topic extraction
  - Rating distribution analysis

- **📊 Competitor Analysis**
  - Similar app detection
  - Feature comparison
  - Strength/weakness identification
  - Similarity scoring

- **📤 Data Export**
  - CSV, JSON, XLSX formats
  - Custom date ranges
  - Bulk export capabilities

---

## 🏗️ Architecture

```
AppMetrics Sentinel
├── backend/                 # FastAPI Backend
│   ├── main.py             # API entry point
│   ├── models/             # Pydantic data models
│   │   └── app_metrics.py
│   ├── services/           # Business logic
│   │   ├── metrics_service.py
│   │   ├── forecast_service.py
│   │   └── api_integrations.py
│   └── utils/              # Utilities
│       └── auth.py         # Authentication
│
├── frontend/               # Streamlit Frontend
│   └── app.py             # Dashboard UI
│
├── tests/                  # Test suite
│   └── test_backend.py    # Comprehensive API tests
│
├── docker-compose.yml      # Multi-container orchestration
├── Dockerfile.backend      # Backend container
├── Dockerfile.frontend     # Frontend container
└── requirements.txt        # Python dependencies
```

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern async web framework
- **Pydantic** - Data validation
- **pandas** - Data processing
- **scikit-learn** - Machine learning & forecasting
- **aiohttp** - Async HTTP client for API integrations
- **JWT** - Authentication tokens
- **Passlib** - Password hashing

### Frontend
- **Streamlit** - Interactive web dashboard
- **Plotly** - Advanced data visualizations
- **Pandas** - Data manipulation

### Infrastructure
- **Docker** - Containerization
- **Docker Compose** - Multi-service orchestration
- **Redis** - Caching (optional)
- **pytest** - Testing framework

---

## 📦 Installation & Setup

### Prerequisites

- Python 3.12+
- Docker & Docker Compose (optional)
- Git

### Option 1: Local Development

```bash
# Clone the repository
git clone <repository-url>
cd appmetrics-sentinel

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run backend (Terminal 1)
cd backend
python -m uvicorn main:app --reload --port 8000

# Run frontend (Terminal 2)
cd frontend
streamlit run app.py
```

Access the application:
- **Frontend Dashboard**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Option 2: Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up --build

# Run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Access the application:
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=backend --cov-report=html

# Run specific test class
pytest tests/test_backend.py::TestAppSearch -v

# Run tests in parallel
pytest tests/ -n auto
```

### Test Coverage

The test suite includes:
- ✅ Health check endpoints
- ✅ App search functionality
- ✅ Metrics retrieval
- ✅ Forecasting algorithms
- ✅ Gap analysis
- ✅ Review sentiment analysis
- ✅ Competitor analysis
- ✅ Data export
- ✅ Service layer unit tests

---

## 📖 API Documentation

### Key Endpoints

#### Search Apps
```bash
POST /api/search
{
  "query": "fitness",
  "platform": "ios",
  "limit": 10
}
```

#### Get App Metrics
```bash
GET /api/apps/{app_id}/metrics?platform=ios&days=30
```

#### Market Gap Analysis
```bash
POST /api/gap-analysis
{
  "niche": "meditation",
  "min_downloads": 1000,
  "max_competitors": 50
}
```

#### Forecast Metrics
```bash
POST /api/forecast/{app_id}?platform=ios&forecast_days=30
```

#### Get Reviews with Sentiment
```bash
GET /api/apps/{app_id}/reviews?platform=ios&limit=100&sentiment=positive
```

Full API documentation available at: http://localhost:8000/docs

---

## 🎨 Frontend Features

### Dashboard Pages

1. **🏠 Dashboard** - Overview with key metrics and trends
2. **🔍 App Search** - Search and discover apps
3. **📈 Market Gap Analysis** - Identify opportunities
4. **📊 Trending Apps** - See what's hot
5. **💬 Review Sentiment** - Analyze user feedback
6. **🔮 Forecast & Predictions** - ML-powered forecasts

### Interactive Visualizations

- Line charts for trends
- Bar charts for comparisons
- Pie charts for distributions
- Gauge charts for opportunity scores
- Scatter plots for correlations
- Time series with confidence intervals

---

## 🔐 Authentication

Simple JWT-based authentication is implemented. For production:

```python
# Demo credentials
username: demo
password: password123
```

**Important**: Change `SECRET_KEY` in `backend/utils/auth.py` for production!

---

## 🚀 Deployment

### Heroku

```bash
# Install Heroku CLI
# Login
heroku login

# Create app
heroku create appmetrics-sentinel

# Set environment variables
heroku config:set SECRET_KEY=your_secret_key

# Deploy
git push heroku main
```

### Railway

1. Connect GitHub repository
2. Add two services: `backend` and `frontend`
3. Set build commands:
   - Backend: `cd backend && pip install -r ../requirements.txt`
   - Frontend: `pip install -r requirements.txt`
4. Set start commands:
   - Backend: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
   - Frontend: `streamlit run frontend/app.py --server.port $PORT`

### AWS/GCP/Azure

Use Docker images for easy deployment:

```bash
# Build images
docker build -f Dockerfile.backend -t appmetrics-backend .
docker build -f Dockerfile.frontend -t appmetrics-frontend .

# Tag and push to container registry
docker tag appmetrics-backend:latest your-registry/appmetrics-backend:latest
docker push your-registry/appmetrics-backend:latest
```

---

## 🔧 Configuration

### Environment Variables

Create `.env` file:

```env
# API Configuration
API_KEY=your_api_key_here
SECRET_KEY=your_secret_key_here

# External API Keys (for production integrations)
APPTWEAK_API_KEY=your_apptweak_key
YOUTUBE_API_KEY=your_youtube_key
TWITTER_BEARER_TOKEN=your_twitter_token

# Redis (optional)
REDIS_URL=redis://localhost:6379

# Database (for production)
DATABASE_URL=postgresql://user:pass@localhost/dbname
```

---

## 📊 Demo Data vs Production

Current implementation uses **realistic demo data** for demonstration purposes.

### Production Integration

To integrate with real APIs (AppTweak, Data.ai, etc.):

1. Update `backend/services/api_integrations.py`
2. Add actual API endpoints and authentication
3. Implement rate limiting and caching
4. Add error handling and retries

Example:
```python
# Replace demo data with actual API calls
async def search_apps(self, query: str, ...):
    async with aiohttp.ClientSession() as session:
        async with session.get(
            f"{self.base_url}/search",
            headers={'Authorization': f'Bearer {self.api_key}'},
            params={'q': query}
        ) as response:
            data = await response.json()
            return [AppMetrics(**item) for item in data['results']]
```

---

## 🤝 Contributing

Contributions welcome! Please follow:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8
- Use type hints
- Write docstrings
- Add tests for new features

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙋 Support

For questions or issues:

- 📧 Email: support@appmetrics-sentinel.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/appmetrics-sentinel/issues)
- 📖 Documentation: [Full Docs](https://docs.appmetrics-sentinel.com)

---

## 🗺️ Roadmap

- [ ] Prophet integration for advanced forecasting
- [ ] Real API integrations (AppTweak, Data.ai)
- [ ] PostgreSQL database for data persistence
- [ ] Redis caching layer
- [ ] User authentication with OAuth
- [ ] Multi-user support
- [ ] Scheduled reports and alerts
- [ ] Advanced NLP for review analysis
- [ ] Competitor tracking dashboard
- [ ] Mobile app (React Native)

---

## 💡 Project Highlights

### Demonstrates Expertise In:

✅ **FastAPI** - Modern async backend with comprehensive endpoints
✅ **Streamlit** - Interactive data dashboards
✅ **API Integrations** - REST, OAuth patterns
✅ **Data Processing** - pandas, numpy
✅ **Machine Learning** - scikit-learn forecasting
✅ **Docker** - Multi-service containerization
✅ **Testing** - pytest with 20+ test cases
✅ **Clean Code** - Well-structured, documented, type-hinted

---

**Built with ❤️ for data-driven app research**
