"""
Data models for app metrics and analysis
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum


class Platform(str, Enum):
    IOS = "ios"
    ANDROID = "android"


class SentimentType(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"


class AppMetrics(BaseModel):
    """Complete metrics for an app"""
    app_id: str
    app_name: str
    developer: str
    platform: Platform
    category: str

    # Core metrics
    downloads: int = Field(description="Total downloads")
    revenue: float = Field(description="Estimated revenue in USD")
    rating: float = Field(ge=0, le=5)
    review_count: int

    # Engagement metrics
    retention_rate: float = Field(ge=0, le=100, description="30-day retention %")
    dau: Optional[int] = Field(None, description="Daily Active Users")
    mau: Optional[int] = Field(None, description="Monthly Active Users")

    # Growth metrics
    downloads_last_30d: int
    revenue_last_30d: float
    growth_rate: float = Field(description="Month-over-month growth %")

    # Metadata
    last_updated: datetime
    icon_url: Optional[str] = None
    description: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "app_id": "com.example.app",
                "app_name": "Awesome App",
                "developer": "Example Inc",
                "platform": "ios",
                "category": "Productivity",
                "downloads": 1500000,
                "revenue": 125000.00,
                "rating": 4.5,
                "review_count": 12500,
                "retention_rate": 45.5,
                "downloads_last_30d": 50000,
                "revenue_last_30d": 8500.00,
                "growth_rate": 12.5,
                "last_updated": "2025-11-08T00:00:00"
            }
        }


class AppSearchQuery(BaseModel):
    """Search query parameters"""
    query: str
    category: Optional[str] = None
    platform: Platform = Platform.IOS
    min_rating: Optional[float] = Field(None, ge=0, le=5)
    min_downloads: Optional[int] = None
    sort_by: str = Field("relevance", description="relevance|downloads|rating|revenue")
    limit: int = Field(10, ge=1, le=100)


class TimeSeriesData(BaseModel):
    """Time series data point"""
    date: datetime
    value: float
    metric_type: str  # downloads, revenue, rating, etc.


class ForecastResult(BaseModel):
    """Forecast prediction result"""
    date: datetime
    predicted_value: float
    lower_bound: float
    upper_bound: float
    confidence: float = Field(ge=0, le=1)


class GapAnalysis(BaseModel):
    """Market gap analysis results"""
    niche: str
    total_apps_analyzed: int
    opportunity_score: float = Field(ge=0, le=100, description="Overall opportunity score")

    # Market insights
    avg_downloads: int
    avg_revenue: float
    avg_rating: float
    competition_level: str  # low|medium|high

    # Gaps identified
    underserved_keywords: List[str]
    recommended_features: List[str]
    weak_competitors: List[Dict]  # Apps with low ratings/poor retention

    # Recommendations
    suggested_price_point: Optional[float] = None
    target_audience: Optional[str] = None
    monetization_strategy: Optional[str] = None


class Review(BaseModel):
    """App review with sentiment"""
    review_id: str
    app_id: str
    author: str
    rating: int = Field(ge=1, le=5)
    title: str
    content: str
    date: datetime

    # NLP Analysis
    sentiment: SentimentType
    sentiment_score: float = Field(ge=-1, le=1)
    key_topics: List[str] = []
    is_verified: bool = False


class CompetitorAnalysis(BaseModel):
    """Competitor comparison data"""
    app_id: str
    app_name: str
    similarity_score: float = Field(ge=0, le=100)

    # Comparative metrics
    downloads_diff: int  # difference from target app
    revenue_diff: float
    rating_diff: float

    # Strengths/Weaknesses
    strengths: List[str]
    weaknesses: List[str]

    # Feature comparison
    unique_features: List[str]
    missing_features: List[str]


class TrendingApp(BaseModel):
    """Trending app summary"""
    app_id: str
    app_name: str
    platform: Platform
    category: str
    rank: int
    rank_change: int  # +/- position change
    downloads_velocity: float  # downloads per day
    rating: float
    icon_url: Optional[str] = None
