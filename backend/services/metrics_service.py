"""
Metrics Service - Core business logic for app metrics analysis
"""

import pandas as pd
import numpy as np
from typing import List, Optional, Dict
from datetime import datetime, timedelta
import asyncio
from collections import Counter

from models.app_metrics import (
    AppMetrics,
    GapAnalysis,
    Review,
    SentimentType,
    CompetitorAnalysis
)


class MetricsService:
    """Service for app metrics analysis and processing"""

    def __init__(self):
        # In production, these would connect to real data sources
        self.cache = {}

    async def get_app_metrics(
        self,
        app_id: str,
        platform: str,
        days: int = 30
    ) -> Optional[AppMetrics]:
        """
        Retrieve comprehensive metrics for an app

        Args:
            app_id: App identifier
            platform: ios or android
            days: Historical data range

        Returns:
            AppMetrics object with complete data
        """
        # Simulate API call with realistic demo data
        await asyncio.sleep(0.1)  # Simulate API latency

        # Generate realistic demo data
        return self._generate_demo_metrics(app_id, platform)

    async def get_historical_data(
        self,
        app_id: str,
        platform: str,
        days: int = 90
    ) -> pd.DataFrame:
        """
        Get historical time series data for forecasting

        Returns:
            DataFrame with date, downloads, revenue columns
        """
        dates = pd.date_range(
            end=datetime.now(),
            periods=days,
            freq='D'
        )

        # Generate realistic time series with trend + seasonality
        trend = np.linspace(5000, 8000, days)
        seasonality = 1000 * np.sin(np.linspace(0, 4 * np.pi, days))
        noise = np.random.normal(0, 500, days)

        downloads = trend + seasonality + noise
        downloads = np.maximum(downloads, 0).astype(int)

        revenue = downloads * np.random.uniform(0.5, 2.0, days)

        df = pd.DataFrame({
            'date': dates,
            'downloads': downloads,
            'revenue': revenue,
            'rating': np.random.uniform(4.0, 5.0, days)
        })

        return df

    async def analyze_market_gaps(
        self,
        niche: str,
        min_downloads: int = 1000,
        max_competitors: int = 50
    ) -> GapAnalysis:
        """
        Perform comprehensive market gap analysis

        Identifies:
        - Underserved keywords
        - Weak competitors
        - Market opportunities
        """
        await asyncio.sleep(0.2)  # Simulate analysis time

        # Demo: Generate realistic gap analysis
        competitors_data = self._generate_competitor_data(niche, max_competitors)

        # Calculate metrics
        df = pd.DataFrame(competitors_data)
        avg_downloads = int(df['downloads'].mean())
        avg_revenue = float(df['revenue'].mean())
        avg_rating = float(df['rating'].mean())

        # Competition level based on number and quality of competitors
        if len(competitors_data) < 10 or avg_rating < 3.5:
            competition_level = "low"
        elif len(competitors_data) < 30 and avg_rating < 4.0:
            competition_level = "medium"
        else:
            competition_level = "high"

        # Opportunity score (0-100)
        # Higher score = better opportunity
        opportunity_score = self._calculate_opportunity_score(
            num_competitors=len(competitors_data),
            avg_rating=avg_rating,
            avg_downloads=avg_downloads
        )

        # Identify weak competitors
        weak_competitors = [
            {
                "app_id": comp['app_id'],
                "app_name": comp['app_name'],
                "rating": comp['rating'],
                "downloads": comp['downloads'],
                "weakness": "Low rating" if comp['rating'] < 3.5 else "Poor retention"
            }
            for comp in competitors_data
            if comp['rating'] < 3.8 or comp['retention_rate'] < 30
        ][:5]

        # Generate recommendations
        underserved_keywords = self._find_keyword_gaps(niche)
        recommended_features = self._suggest_features(niche, competitors_data)

        return GapAnalysis(
            niche=niche,
            total_apps_analyzed=len(competitors_data),
            opportunity_score=opportunity_score,
            avg_downloads=avg_downloads,
            avg_revenue=avg_revenue,
            avg_rating=avg_rating,
            competition_level=competition_level,
            underserved_keywords=underserved_keywords,
            recommended_features=recommended_features,
            weak_competitors=weak_competitors,
            suggested_price_point=self._calculate_optimal_price(avg_revenue, avg_downloads),
            target_audience=f"{niche.title()} enthusiasts and professionals",
            monetization_strategy="Freemium with premium features"
        )

    async def get_reviews_with_sentiment(
        self,
        app_id: str,
        platform: str,
        limit: int = 100,
        sentiment_filter: Optional[str] = None
    ) -> List[Review]:
        """
        Get app reviews with NLP sentiment analysis

        Uses basic sentiment analysis on review text
        """
        await asyncio.sleep(0.15)

        # Generate demo reviews
        reviews = self._generate_demo_reviews(app_id, limit)

        # Filter by sentiment if requested
        if sentiment_filter:
            reviews = [
                r for r in reviews
                if r.sentiment.value == sentiment_filter
            ]

        return reviews

    async def find_competitors(
        self,
        app_id: str,
        platform: str,
        limit: int = 10
    ) -> List[CompetitorAnalysis]:
        """
        Find and analyze similar/competing apps
        """
        await asyncio.sleep(0.2)

        # Generate competitor analysis
        competitors = []
        for i in range(limit):
            competitors.append(
                CompetitorAnalysis(
                    app_id=f"competitor_{i}",
                    app_name=f"Competitor App {i+1}",
                    similarity_score=np.random.uniform(60, 95),
                    downloads_diff=np.random.randint(-50000, 50000),
                    revenue_diff=np.random.uniform(-10000, 10000),
                    rating_diff=np.random.uniform(-0.5, 0.5),
                    strengths=[
                        "Better UI/UX",
                        "More features",
                        "Active community"
                    ][:np.random.randint(1, 4)],
                    weaknesses=[
                        "Higher price point",
                        "Fewer updates",
                        "Poor customer support"
                    ][:np.random.randint(1, 3)],
                    unique_features=[
                        "AI-powered recommendations",
                        "Offline mode",
                        "Cross-platform sync"
                    ][:np.random.randint(1, 4)],
                    missing_features=[
                        "Dark mode",
                        "Widget support",
                        "Analytics dashboard"
                    ][:np.random.randint(0, 3)]
                )
            )

        return sorted(competitors, key=lambda x: x.similarity_score, reverse=True)

    async def export_data(
        self,
        app_id: str,
        format: str,
        days: int
    ) -> Dict:
        """
        Export metrics data in requested format
        """
        df = await self.get_historical_data(app_id, "ios", days)

        if format == "csv":
            csv_data = df.to_csv(index=False)
            return {"data": csv_data, "format": "csv"}
        elif format == "json":
            json_data = df.to_json(orient="records", date_format="iso")
            return {"data": json_data, "format": "json"}
        else:  # xlsx
            # In production, use openpyxl to generate Excel file
            return {"data": "Excel export placeholder", "format": "xlsx"}

    # Helper methods
    def _generate_demo_metrics(self, app_id: str, platform: str) -> AppMetrics:
        """Generate realistic demo metrics"""
        return AppMetrics(
            app_id=app_id,
            app_name=f"App {app_id.split('.')[-1].title()}",
            developer="Demo Developer Inc",
            platform=platform,
            category=np.random.choice([
                "Productivity", "Games", "Social", "Finance",
                "Health & Fitness", "Education", "Entertainment"
            ]),
            downloads=np.random.randint(100000, 5000000),
            revenue=np.random.uniform(10000, 500000),
            rating=np.random.uniform(3.5, 5.0),
            review_count=np.random.randint(500, 50000),
            retention_rate=np.random.uniform(25, 65),
            dau=np.random.randint(5000, 100000),
            mau=np.random.randint(50000, 500000),
            downloads_last_30d=np.random.randint(10000, 200000),
            revenue_last_30d=np.random.uniform(5000, 50000),
            growth_rate=np.random.uniform(-10, 30),
            last_updated=datetime.utcnow(),
            icon_url=f"https://via.placeholder.com/150?text={app_id}"
        )

    def _generate_competitor_data(self, niche: str, max_competitors: int) -> List[Dict]:
        """Generate competitor data for gap analysis"""
        competitors = []
        for i in range(max_competitors):
            competitors.append({
                'app_id': f"{niche.lower()}_app_{i}",
                'app_name': f"{niche.title()} App {i+1}",
                'downloads': np.random.randint(1000, 1000000),
                'revenue': np.random.uniform(500, 100000),
                'rating': np.random.uniform(2.5, 5.0),
                'retention_rate': np.random.uniform(15, 70)
            })
        return competitors

    def _calculate_opportunity_score(
        self,
        num_competitors: int,
        avg_rating: float,
        avg_downloads: int
    ) -> float:
        """Calculate market opportunity score (0-100)"""
        # Lower competition = higher score
        competition_score = max(0, 100 - (num_competitors * 2))

        # Lower avg rating = higher opportunity
        rating_score = max(0, (5.0 - avg_rating) * 20)

        # Moderate downloads = sweet spot
        if avg_downloads < 10000:
            download_score = 50
        elif avg_downloads < 100000:
            download_score = 80
        else:
            download_score = 30

        # Weighted average
        opportunity = (
            competition_score * 0.4 +
            rating_score * 0.3 +
            download_score * 0.3
        )

        return round(min(100, max(0, opportunity)), 1)

    def _find_keyword_gaps(self, niche: str) -> List[str]:
        """Identify underserved keywords"""
        keyword_templates = [
            f"{niche} tracker",
            f"best {niche} app",
            f"{niche} planner",
            f"free {niche}",
            f"{niche} analytics",
            f"professional {niche}",
            f"{niche} dashboard",
            f"{niche} insights"
        ]
        return np.random.choice(keyword_templates, size=5, replace=False).tolist()

    def _suggest_features(self, niche: str, competitors_data: List[Dict]) -> List[str]:
        """Suggest features based on competitor analysis"""
        feature_pool = [
            "Advanced analytics dashboard",
            "AI-powered recommendations",
            "Offline mode support",
            "Real-time notifications",
            "Custom reporting",
            "API integration",
            "Team collaboration",
            "Export to multiple formats",
            "Dark mode",
            "Widget support"
        ]
        return np.random.choice(feature_pool, size=5, replace=False).tolist()

    def _calculate_optimal_price(self, avg_revenue: float, avg_downloads: int) -> float:
        """Calculate suggested price point"""
        if avg_downloads == 0:
            return 2.99

        avg_price = avg_revenue / avg_downloads
        # Suggest slightly below average for competitive advantage
        suggested = avg_price * 0.85
        return round(min(9.99, max(0.99, suggested)), 2)

    def _generate_demo_reviews(self, app_id: str, limit: int) -> List[Review]:
        """Generate demo reviews with sentiment"""
        reviews = []
        sentiments = [SentimentType.POSITIVE, SentimentType.NEUTRAL, SentimentType.NEGATIVE]
        sentiment_weights = [0.6, 0.25, 0.15]  # 60% positive, 25% neutral, 15% negative

        positive_reviews = [
            ("Amazing app!", "This app has changed my workflow completely. Highly recommend!"),
            ("Love it", "Great features and intuitive design. Worth every penny."),
            ("Excellent", "Best app in its category. The updates keep getting better."),
            ("Perfect", "Does exactly what I need. No complaints at all."),
        ]

        neutral_reviews = [
            ("Good app", "It's decent, does the job. Could use more features."),
            ("Not bad", "Works as expected. Nothing special but gets the job done."),
        ]

        negative_reviews = [
            ("Disappointing", "Crashes frequently. Needs major bug fixes."),
            ("Not worth it", "Too expensive for what it offers. Many better alternatives."),
        ]

        for i in range(limit):
            sentiment = np.random.choice(sentiments, p=sentiment_weights)

            if sentiment == SentimentType.POSITIVE:
                title, content = positive_reviews[i % len(positive_reviews)]
                rating = np.random.randint(4, 6)
                sentiment_score = np.random.uniform(0.5, 1.0)
            elif sentiment == SentimentType.NEUTRAL:
                title, content = neutral_reviews[i % len(neutral_reviews)]
                rating = 3
                sentiment_score = np.random.uniform(-0.2, 0.2)
            else:
                title, content = negative_reviews[i % len(negative_reviews)]
                rating = np.random.randint(1, 3)
                sentiment_score = np.random.uniform(-1.0, -0.5)

            reviews.append(
                Review(
                    review_id=f"review_{i}",
                    app_id=app_id,
                    author=f"User{i}",
                    rating=rating,
                    title=title,
                    content=content,
                    date=datetime.now() - timedelta(days=np.random.randint(1, 90)),
                    sentiment=sentiment,
                    sentiment_score=sentiment_score,
                    key_topics=["features", "design", "performance"][:np.random.randint(1, 4)],
                    is_verified=np.random.choice([True, False], p=[0.7, 0.3])
                )
            )

        return reviews
