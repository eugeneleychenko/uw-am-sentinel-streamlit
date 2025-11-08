"""
API Integrations Service
Demonstrates integration with external APIs (AppTweak, Data.ai style)
"""

import asyncio
import aiohttp
from typing import List, Optional, Dict
import numpy as np
from datetime import datetime

from models.app_metrics import AppMetrics, TrendingApp, Platform


class AppStoreAPIService:
    """
    Service for integrating with app store APIs
    Demo implementation with realistic data structure
    """

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or "demo_api_key"
        self.base_url = "https://api.appmetrics-demo.com/v1"  # Demo URL

    async def search_apps(
        self,
        query: str,
        platform: str,
        category: Optional[str] = None,
        limit: int = 10
    ) -> List[AppMetrics]:
        """
        Search apps via external API
        Demonstrates REST API integration pattern
        """
        # Simulate API call
        await asyncio.sleep(0.2)

        # In production, this would be:
        # async with aiohttp.ClientSession() as session:
        #     async with session.get(
        #         f"{self.base_url}/search",
        #         params={
        #             'query': query,
        #             'platform': platform,
        #             'category': category,
        #             'limit': limit
        #         },
        #         headers={'Authorization': f'Bearer {self.api_key}'}
        #     ) as response:
        #         data = await response.json()
        #         return [AppMetrics(**item) for item in data['results']]

        # Demo data
        results = []
        categories = ['Productivity', 'Games', 'Social', 'Finance', 'Health & Fitness']

        for i in range(limit):
            results.append(
                AppMetrics(
                    app_id=f"com.{query.lower().replace(' ', '')}.app{i}",
                    app_name=f"{query.title()} App {i+1}",
                    developer=f"Developer {i+1}",
                    platform=platform,
                    category=category or np.random.choice(categories),
                    downloads=np.random.randint(50000, 2000000),
                    revenue=np.random.uniform(5000, 200000),
                    rating=np.random.uniform(3.5, 5.0),
                    review_count=np.random.randint(100, 25000),
                    retention_rate=np.random.uniform(30, 60),
                    dau=np.random.randint(2000, 50000),
                    mau=np.random.randint(20000, 200000),
                    downloads_last_30d=np.random.randint(5000, 100000),
                    revenue_last_30d=np.random.uniform(2000, 25000),
                    growth_rate=np.random.uniform(-5, 25),
                    last_updated=datetime.utcnow(),
                    icon_url=f"https://via.placeholder.com/150?text={query}",
                    description=f"A comprehensive {query.lower()} application with advanced features."
                )
            )

        return results

    async def get_trending(
        self,
        category: Optional[str],
        platform: str,
        limit: int = 20
    ) -> List[TrendingApp]:
        """
        Get trending apps from app stores
        """
        await asyncio.sleep(0.15)

        trending = []
        for rank in range(1, limit + 1):
            trending.append(
                TrendingApp(
                    app_id=f"trending_app_{rank}",
                    app_name=f"Trending App #{rank}",
                    platform=Platform(platform),
                    category=category or "All",
                    rank=rank,
                    rank_change=np.random.randint(-10, 10),
                    downloads_velocity=np.random.uniform(1000, 50000),
                    rating=np.random.uniform(4.0, 5.0),
                    icon_url=f"https://via.placeholder.com/150?text=Rank{rank}"
                )
            )

        return trending

    async def get_app_details(
        self,
        app_id: str,
        platform: str
    ) -> Dict:
        """
        Get detailed app information
        Demonstrates detailed API data fetching
        """
        await asyncio.sleep(0.1)

        # Simulate API response
        return {
            'app_id': app_id,
            'platform': platform,
            'metadata': {
                'version': '2.1.0',
                'size_mb': np.random.randint(50, 500),
                'age_rating': '12+',
                'languages': ['English', 'Spanish', 'French'],
                'requires_os': 'iOS 14.0+' if platform == 'ios' else 'Android 8.0+'
            },
            'publisher': {
                'name': 'Demo Publisher Inc',
                'website': 'https://example.com',
                'support_email': 'support@example.com'
            },
            'screenshots': [
                f'https://via.placeholder.com/300x600?text=Screenshot{i}'
                for i in range(5)
            ]
        }

    async def fetch_with_oauth(
        self,
        endpoint: str,
        access_token: str
    ) -> Dict:
        """
        Demonstrate OAuth2 API integration
        Shows authentication flow implementation
        """
        # In production:
        # async with aiohttp.ClientSession() as session:
        #     async with session.get(
        #         endpoint,
        #         headers={
        #             'Authorization': f'Bearer {access_token}',
        #             'Content-Type': 'application/json'
        #         }
        #     ) as response:
        #         if response.status == 401:
        #             # Handle token refresh
        #             new_token = await self.refresh_oauth_token()
        #             return await self.fetch_with_oauth(endpoint, new_token)
        #         return await response.json()

        await asyncio.sleep(0.1)
        return {'status': 'success', 'data': 'OAuth demo response'}

    async def batch_fetch_apps(
        self,
        app_ids: List[str],
        platform: str
    ) -> List[AppMetrics]:
        """
        Efficiently fetch multiple apps in batch
        Demonstrates concurrent API calls
        """
        # Use asyncio.gather for concurrent requests
        tasks = [
            self.get_app_details(app_id, platform)
            for app_id in app_ids
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Process results
        apps = []
        for app_id, result in zip(app_ids, results):
            if isinstance(result, Exception):
                print(f"Error fetching {app_id}: {result}")
                continue

            # Transform to AppMetrics
            # (In production, parse actual API response)
            apps.append(
                AppMetrics(
                    app_id=app_id,
                    app_name=f"App {app_id}",
                    developer="Demo Developer",
                    platform=platform,
                    category="Productivity",
                    downloads=np.random.randint(10000, 1000000),
                    revenue=np.random.uniform(1000, 100000),
                    rating=np.random.uniform(3.5, 5.0),
                    review_count=np.random.randint(100, 10000),
                    retention_rate=np.random.uniform(20, 65),
                    downloads_last_30d=np.random.randint(1000, 50000),
                    revenue_last_30d=np.random.uniform(500, 10000),
                    growth_rate=np.random.uniform(-10, 30),
                    last_updated=datetime.utcnow()
                )
            )

        return apps


class YouTubeAPIIntegration:
    """
    Demonstrate integration with YouTube API for founder media scanning
    (As mentioned in job posting requirements)
    """

    def __init__(self, api_key: str = "demo_youtube_api_key"):
        self.api_key = api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"

    async def search_founder_content(
        self,
        founder_name: str,
        app_name: str
    ) -> List[Dict]:
        """
        Search for founder videos related to their app
        """
        await asyncio.sleep(0.2)

        # Demo response structure
        return [
            {
                'video_id': f'demo_video_{i}',
                'title': f'{founder_name} discusses {app_name}',
                'description': 'Founder interview and product demo',
                'views': np.random.randint(1000, 100000),
                'published_at': datetime.utcnow().isoformat(),
                'thumbnail': 'https://via.placeholder.com/320x180?text=Video',
                'duration': '15:30',
                'engagement_rate': np.random.uniform(3, 10)
            }
            for i in range(5)
        ]


class TwitterAPIIntegration:
    """
    Demonstrate Twitter/X API integration for social monitoring
    """

    def __init__(self, bearer_token: str = "demo_twitter_bearer_token"):
        self.bearer_token = bearer_token

    async def get_founder_tweets(
        self,
        username: str,
        max_results: int = 10
    ) -> List[Dict]:
        """
        Fetch founder tweets about their app
        """
        await asyncio.sleep(0.15)

        return [
            {
                'tweet_id': f'tweet_{i}',
                'text': f'Exciting update coming to our app! #startup #appdev',
                'created_at': datetime.utcnow().isoformat(),
                'likes': np.random.randint(10, 1000),
                'retweets': np.random.randint(5, 200),
                'replies': np.random.randint(2, 50)
            }
            for i in range(max_results)
        ]
