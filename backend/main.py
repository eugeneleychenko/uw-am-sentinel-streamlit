"""
AppMetrics Sentinel - FastAPI Backend
Main application entry point with API endpoints
"""

from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional, Dict
import uvicorn
from datetime import datetime, timedelta

from models.app_metrics import AppMetrics, AppSearchQuery, GapAnalysis
from services.metrics_service import MetricsService
from services.forecast_service import ForecastService
from services.api_integrations import AppStoreAPIService
from utils.auth import verify_token

app = FastAPI(
    title="AppMetrics Sentinel API",
    description="iOS/Android app research and gap analysis platform",
    version="1.0.0"
)

# CORS middleware for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Service instances
metrics_service = MetricsService()
forecast_service = ForecastService()
api_service = AppStoreAPIService()


# Models
class AppSearchRequest(BaseModel):
    query: str
    category: Optional[str] = None
    platform: str = "ios"  # ios or android
    limit: int = 10


class MetricsRequest(BaseModel):
    app_id: str
    platform: str = "ios"
    days: int = 30


class GapAnalysisRequest(BaseModel):
    niche: str
    min_downloads: int = 1000
    max_competitors: int = 50


# Health check
@app.get("/")
async def root():
    return {
        "service": "AppMetrics Sentinel API",
        "status": "operational",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


# App Search & Discovery
@app.post("/api/search", response_model=List[AppMetrics])
async def search_apps(request: AppSearchRequest):
    """
    Search for apps across iOS/Android platforms
    Integrates with AppTweak/Data.ai-style APIs
    """
    try:
        results = await api_service.search_apps(
            query=request.query,
            platform=request.platform,
            category=request.category,
            limit=request.limit
        )
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/apps/{app_id}/metrics", response_model=AppMetrics)
async def get_app_metrics(
    app_id: str,
    platform: str = Query("ios", enum=["ios", "android"]),
    days: int = Query(30, ge=1, le=365)
):
    """
    Get detailed metrics for a specific app
    Returns downloads, revenue, retention, ratings
    """
    try:
        metrics = await metrics_service.get_app_metrics(
            app_id=app_id,
            platform=platform,
            days=days
        )
        if not metrics:
            raise HTTPException(status_code=404, detail="App not found")
        return metrics
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/forecast/{app_id}")
async def forecast_metrics(
    app_id: str,
    platform: str = Query("ios"),
    forecast_days: int = Query(30, ge=7, le=90)
):
    """
    Generate forecast for app metrics using Prophet/ML
    Predicts downloads, revenue trends
    """
    try:
        # Get historical data
        historical = await metrics_service.get_historical_data(app_id, platform, days=90)

        # Generate forecast
        forecast = forecast_service.forecast_downloads(
            historical_data=historical,
            periods=forecast_days
        )

        return {
            "app_id": app_id,
            "platform": platform,
            "forecast_days": forecast_days,
            "predictions": forecast
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Gap Analysis
@app.post("/api/gap-analysis", response_model=GapAnalysis)
async def analyze_gaps(request: GapAnalysisRequest):
    """
    Analyze market gaps in a specific niche
    Returns underserved categories and opportunities
    """
    try:
        analysis = await metrics_service.analyze_market_gaps(
            niche=request.niche,
            min_downloads=request.min_downloads,
            max_competitors=request.max_competitors
        )
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Trending & Rankings
@app.get("/api/trending")
async def get_trending_apps(
    category: Optional[str] = None,
    platform: str = Query("ios"),
    limit: int = Query(20)
):
    """
    Get trending apps by category
    """
    try:
        trending = await api_service.get_trending(
            category=category,
            platform=platform,
            limit=limit
        )
        return trending
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Reviews & Sentiment Analysis
@app.get("/api/apps/{app_id}/reviews")
async def get_app_reviews(
    app_id: str,
    platform: str = Query("ios"),
    limit: int = Query(100),
    sentiment: Optional[str] = Query(None, enum=["positive", "negative", "neutral"])
):
    """
    Get app reviews with NLP sentiment analysis
    """
    try:
        reviews = await metrics_service.get_reviews_with_sentiment(
            app_id=app_id,
            platform=platform,
            limit=limit,
            sentiment_filter=sentiment
        )
        return reviews
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Competitor Analysis
@app.get("/api/apps/{app_id}/competitors")
async def get_competitors(
    app_id: str,
    platform: str = Query("ios"),
    limit: int = Query(10)
):
    """
    Find similar/competing apps
    """
    try:
        competitors = await metrics_service.find_competitors(
            app_id=app_id,
            platform=platform,
            limit=limit
        )
        return competitors
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Data Export
@app.get("/api/export/{app_id}")
async def export_metrics(
    app_id: str,
    format: str = Query("csv", enum=["csv", "json", "xlsx"]),
    days: int = Query(30)
):
    """
    Export app metrics data in various formats
    """
    try:
        data = await metrics_service.export_data(
            app_id=app_id,
            format=format,
            days=days
        )
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
