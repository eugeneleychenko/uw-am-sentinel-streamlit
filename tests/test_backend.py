"""
Comprehensive tests for AppMetrics Sentinel Backend
Tests FastAPI endpoints, data processing, and forecasting
"""

import pytest
from httpx import AsyncClient
from fastapi.testclient import TestClient
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from backend.main import app
from backend.services.metrics_service import MetricsService
from backend.services.forecast_service import ForecastService
from backend.services.api_integrations import AppStoreAPIService
import pandas as pd
import numpy as np


# Test client
client = TestClient(app)


class TestHealthEndpoints:
    """Test basic health and status endpoints"""

    def test_root_endpoint(self):
        """Test root endpoint returns correct service info"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["service"] == "AppMetrics Sentinel API"
        assert data["status"] == "operational"
        assert "version" in data

    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data


class TestAppSearch:
    """Test app search functionality"""

    def test_search_apps_success(self):
        """Test successful app search"""
        response = client.post("/api/search", json={
            "query": "fitness",
            "platform": "ios",
            "limit": 5
        })
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) <= 5

        # Verify data structure
        if len(data) > 0:
            app = data[0]
            assert "app_id" in app
            assert "app_name" in app
            assert "platform" in app
            assert "downloads" in app
            assert "rating" in app

    def test_search_apps_with_category(self):
        """Test app search with category filter"""
        response = client.post("/api/search", json={
            "query": "meditation",
            "platform": "ios",
            "category": "Health & Fitness",
            "limit": 10
        })
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_search_apps_android(self):
        """Test app search on Android platform"""
        response = client.post("/api/search", json={
            "query": "productivity",
            "platform": "android",
            "limit": 5
        })
        assert response.status_code == 200


class TestAppMetrics:
    """Test app metrics endpoints"""

    def test_get_app_metrics(self):
        """Test getting metrics for a specific app"""
        response = client.get(
            "/api/apps/com.example.app/metrics",
            params={"platform": "ios", "days": 30}
        )
        assert response.status_code == 200
        data = response.json()

        # Verify required fields
        assert data["app_id"] == "com.example.app"
        assert "downloads" in data
        assert "revenue" in data
        assert "rating" in data
        assert "retention_rate" in data
        assert data["rating"] >= 0 and data["rating"] <= 5

    def test_get_app_metrics_custom_days(self):
        """Test metrics with custom time range"""
        response = client.get(
            "/api/apps/test.app/metrics",
            params={"platform": "ios", "days": 90}
        )
        assert response.status_code == 200


class TestForecast:
    """Test forecasting functionality"""

    def test_forecast_metrics(self):
        """Test forecast generation"""
        response = client.post(
            "/api/forecast/com.example.app",
            params={"platform": "ios", "forecast_days": 30}
        )
        assert response.status_code == 200
        data = response.json()

        assert "app_id" in data
        assert "predictions" in data
        assert len(data["predictions"]) == 30

        # Verify prediction structure
        prediction = data["predictions"][0]
        assert "date" in prediction
        assert "predicted_downloads" in prediction
        assert "lower_bound" in prediction
        assert "upper_bound" in prediction
        assert "confidence" in prediction

    def test_forecast_custom_period(self):
        """Test forecast with custom period"""
        response = client.post(
            "/api/forecast/test.app",
            params={"platform": "ios", "forecast_days": 60}
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data["predictions"]) == 60


class TestGapAnalysis:
    """Test market gap analysis"""

    def test_gap_analysis_success(self):
        """Test successful gap analysis"""
        response = client.post("/api/gap-analysis", json={
            "niche": "meditation",
            "min_downloads": 1000,
            "max_competitors": 30
        })
        assert response.status_code == 200
        data = response.json()

        # Verify analysis structure
        assert "niche" in data
        assert "opportunity_score" in data
        assert "competition_level" in data
        assert "underserved_keywords" in data
        assert "recommended_features" in data
        assert "weak_competitors" in data

        # Verify score is in valid range
        assert data["opportunity_score"] >= 0
        assert data["opportunity_score"] <= 100

        # Verify competition level is valid
        assert data["competition_level"] in ["low", "medium", "high"]

    def test_gap_analysis_different_niche(self):
        """Test gap analysis for different niche"""
        response = client.post("/api/gap-analysis", json={
            "niche": "budgeting",
            "min_downloads": 5000,
            "max_competitors": 50
        })
        assert response.status_code == 200


class TestReviews:
    """Test review and sentiment analysis"""

    def test_get_reviews(self):
        """Test getting app reviews"""
        response = client.get(
            "/api/apps/com.example.app/reviews",
            params={"platform": "ios", "limit": 50}
        )
        assert response.status_code == 200
        data = response.json()

        assert isinstance(data, list)
        assert len(data) <= 50

        # Verify review structure
        if len(data) > 0:
            review = data[0]
            assert "review_id" in review
            assert "rating" in review
            assert "sentiment" in review
            assert "sentiment_score" in review
            assert review["sentiment"] in ["positive", "negative", "neutral"]
            assert review["rating"] >= 1 and review["rating"] <= 5

    def test_get_reviews_with_sentiment_filter(self):
        """Test filtering reviews by sentiment"""
        response = client.get(
            "/api/apps/test.app/reviews",
            params={"platform": "ios", "limit": 100, "sentiment": "positive"}
        )
        assert response.status_code == 200
        data = response.json()

        # All reviews should be positive
        for review in data:
            assert review["sentiment"] == "positive"


class TestTrending:
    """Test trending apps endpoint"""

    def test_get_trending_apps(self):
        """Test getting trending apps"""
        response = client.get(
            "/api/trending",
            params={"platform": "ios", "limit": 20}
        )
        assert response.status_code == 200
        data = response.json()

        assert isinstance(data, list)
        assert len(data) <= 20

        # Verify trending app structure
        if len(data) > 0:
            app = data[0]
            assert "app_id" in app
            assert "rank" in app
            assert "downloads_velocity" in app

    def test_get_trending_with_category(self):
        """Test trending apps with category filter"""
        response = client.get(
            "/api/trending",
            params={"platform": "ios", "category": "Games", "limit": 10}
        )
        assert response.status_code == 200


class TestCompetitors:
    """Test competitor analysis"""

    def test_find_competitors(self):
        """Test finding competitor apps"""
        response = client.get(
            "/api/apps/com.example.app/competitors",
            params={"platform": "ios", "limit": 10}
        )
        assert response.status_code == 200
        data = response.json()

        assert isinstance(data, list)
        assert len(data) <= 10

        # Verify competitor structure
        if len(data) > 0:
            competitor = data[0]
            assert "app_id" in competitor
            assert "similarity_score" in competitor
            assert "strengths" in competitor
            assert "weaknesses" in competitor


class TestDataExport:
    """Test data export functionality"""

    def test_export_csv(self):
        """Test CSV export"""
        response = client.get(
            "/api/export/com.example.app",
            params={"format": "csv", "days": 30}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["format"] == "csv"
        assert "data" in data

    def test_export_json(self):
        """Test JSON export"""
        response = client.get(
            "/api/export/com.example.app",
            params={"format": "json", "days": 30}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["format"] == "json"


# Service Tests
class TestMetricsService:
    """Test MetricsService class"""

    @pytest.mark.asyncio
    async def test_get_app_metrics(self):
        """Test metrics service"""
        service = MetricsService()
        metrics = await service.get_app_metrics("test.app", "ios", 30)

        assert metrics is not None
        assert metrics.app_id == "test.app"
        assert metrics.platform == "ios"

    @pytest.mark.asyncio
    async def test_get_historical_data(self):
        """Test historical data retrieval"""
        service = MetricsService()
        df = await service.get_historical_data("test.app", "ios", 90)

        assert isinstance(df, pd.DataFrame)
        assert len(df) == 90
        assert "date" in df.columns
        assert "downloads" in df.columns
        assert "revenue" in df.columns


class TestForecastService:
    """Test ForecastService class"""

    def test_forecast_downloads(self):
        """Test download forecasting"""
        service = ForecastService()

        # Create sample historical data
        dates = pd.date_range(end=pd.Timestamp.now(), periods=90, freq='D')
        historical = pd.DataFrame({
            'date': dates,
            'downloads': np.random.randint(5000, 10000, 90),
            'revenue': np.random.uniform(1000, 5000, 90)
        })

        forecast = service.forecast_downloads(historical, periods=30)

        assert len(forecast) == 30
        assert all('predicted_downloads' in f for f in forecast)
        assert all('confidence' in f for f in forecast)

    def test_detect_trends(self):
        """Test trend detection"""
        service = ForecastService()

        # Create trending data
        dates = pd.date_range(end=pd.Timestamp.now(), periods=60, freq='D')
        historical = pd.DataFrame({
            'date': dates,
            'downloads': np.linspace(5000, 10000, 60)  # Upward trend
        })

        trends = service.detect_trends(historical, 'downloads')

        assert 'trend_direction' in trends
        assert 'growth_rate_percent' in trends
        assert trends['trend_direction'] in ['upward', 'downward', 'stable']


class TestAPIIntegrations:
    """Test API integration services"""

    @pytest.mark.asyncio
    async def test_search_apps(self):
        """Test app search integration"""
        service = AppStoreAPIService()
        results = await service.search_apps("fitness", "ios", limit=5)

        assert len(results) <= 5
        assert all(hasattr(app, 'app_id') for app in results)

    @pytest.mark.asyncio
    async def test_get_trending(self):
        """Test trending apps integration"""
        service = AppStoreAPIService()
        trending = await service.get_trending(None, "ios", limit=10)

        assert len(trending) <= 10
        assert all(hasattr(app, 'rank') for app in trending)


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
