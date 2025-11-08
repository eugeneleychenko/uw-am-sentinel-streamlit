"""
Forecast Service - Time series forecasting using Prophet/scikit-learn
"""

import pandas as pd
import numpy as np
from typing import List, Dict
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression


class ForecastService:
    """
    Handles time series forecasting for app metrics
    Uses sklearn for demo (Prophet can be added for production)
    """

    def __init__(self):
        self.model = LinearRegression()

    def forecast_downloads(
        self,
        historical_data: pd.DataFrame,
        periods: int = 30
    ) -> List[Dict]:
        """
        Forecast future downloads using time series analysis

        Args:
            historical_data: DataFrame with 'date' and 'downloads' columns
            periods: Number of days to forecast

        Returns:
            List of forecast predictions with confidence intervals
        """
        # Prepare data
        df = historical_data.copy()
        df['days_since_start'] = (df['date'] - df['date'].min()).dt.days

        # Train simple linear model
        X = df[['days_since_start']].values
        y = df['downloads'].values

        self.model.fit(X, y)

        # Generate predictions
        last_day = df['days_since_start'].max()
        future_days = np.array([[last_day + i] for i in range(1, periods + 1)])

        predictions = self.model.predict(future_days)

        # Calculate confidence intervals (simplified)
        residuals = y - self.model.predict(X)
        std_error = np.std(residuals)

        forecasts = []
        start_date = df['date'].max() + timedelta(days=1)

        for i, pred in enumerate(predictions):
            date = start_date + timedelta(days=i)

            # Confidence interval widens over time
            confidence = 0.95 - (i / periods) * 0.2  # Decreasing confidence
            margin = std_error * (1 + i * 0.1)  # Increasing uncertainty

            forecasts.append({
                'date': date.isoformat(),
                'predicted_downloads': max(0, int(pred)),
                'lower_bound': max(0, int(pred - margin * 2)),
                'upper_bound': int(pred + margin * 2),
                'confidence': round(confidence, 2)
            })

        return forecasts

    def forecast_revenue(
        self,
        historical_data: pd.DataFrame,
        periods: int = 30
    ) -> List[Dict]:
        """Forecast revenue trends"""
        df = historical_data.copy()
        df['days_since_start'] = (df['date'] - df['date'].min()).dt.days

        X = df[['days_since_start']].values
        y = df['revenue'].values

        model = LinearRegression()
        model.fit(X, y)

        last_day = df['days_since_start'].max()
        future_days = np.array([[last_day + i] for i in range(1, periods + 1)])

        predictions = model.predict(future_days)
        residuals = y - model.predict(X)
        std_error = np.std(residuals)

        forecasts = []
        start_date = df['date'].max() + timedelta(days=1)

        for i, pred in enumerate(predictions):
            date = start_date + timedelta(days=i)
            margin = std_error * (1 + i * 0.1)

            forecasts.append({
                'date': date.isoformat(),
                'predicted_revenue': max(0, round(pred, 2)),
                'lower_bound': max(0, round(pred - margin * 2, 2)),
                'upper_bound': round(pred + margin * 2, 2),
                'confidence': round(0.95 - (i / periods) * 0.2, 2)
            })

        return forecasts

    def detect_trends(
        self,
        historical_data: pd.DataFrame,
        metric: str = 'downloads'
    ) -> Dict:
        """
        Detect trends in historical data

        Returns:
            Dictionary with trend analysis
        """
        df = historical_data.copy()

        # Calculate moving averages
        df['ma_7'] = df[metric].rolling(window=7).mean()
        df['ma_30'] = df[metric].rolling(window=30).mean()

        # Recent vs older performance
        recent_avg = df[metric].tail(7).mean()
        older_avg = df[metric].head(30).mean()

        if recent_avg > older_avg * 1.1:
            trend = "upward"
        elif recent_avg < older_avg * 0.9:
            trend = "downward"
        else:
            trend = "stable"

        # Growth rate
        growth_rate = ((recent_avg - older_avg) / older_avg * 100) if older_avg > 0 else 0

        return {
            'trend_direction': trend,
            'growth_rate_percent': round(growth_rate, 2),
            'recent_average': round(recent_avg, 2),
            'historical_average': round(df[metric].mean(), 2),
            'volatility': round(df[metric].std(), 2)
        }

    def seasonal_analysis(
        self,
        historical_data: pd.DataFrame,
        metric: str = 'downloads'
    ) -> Dict:
        """
        Analyze seasonal patterns

        Returns:
            Seasonal insights
        """
        df = historical_data.copy()
        df['day_of_week'] = df['date'].dt.dayofweek
        df['week_of_year'] = df['date'].dt.isocalendar().week

        # Day of week analysis
        dow_avg = df.groupby('day_of_week')[metric].mean()

        best_day = dow_avg.idxmax()
        worst_day = dow_avg.idxmin()

        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

        return {
            'best_day_of_week': days[best_day],
            'worst_day_of_week': days[worst_day],
            'weekend_vs_weekday': {
                'weekend_avg': round(df[df['day_of_week'].isin([5, 6])][metric].mean(), 2),
                'weekday_avg': round(df[~df['day_of_week'].isin([5, 6])][metric].mean(), 2)
            },
            'has_weekly_pattern': bool(dow_avg.std() > dow_avg.mean() * 0.1)
        }
