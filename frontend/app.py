"""
AppMetrics Sentinel - Streamlit Frontend
Interactive dashboard for app metrics research and gap analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import requests
from datetime import datetime, timedelta
import json

# Page configuration
st.set_page_config(
    page_title="AppMetrics Sentinel",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration
API_BASE_URL = "http://localhost:8000"


# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #667eea;
    }
    .stAlert {
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)


# Helper functions
def fetch_api(endpoint: str, params: dict = None) -> dict:
    """Fetch data from FastAPI backend"""
    try:
        response = requests.get(f"{API_BASE_URL}{endpoint}", params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"API Error: {str(e)}")
        return None


def post_api(endpoint: str, data: dict) -> dict:
    """Post data to FastAPI backend"""
    try:
        response = requests.post(f"{API_BASE_URL}{endpoint}", json=data, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"API Error: {str(e)}")
        return None


# Sidebar navigation
st.sidebar.markdown("## 📊 AppMetrics Sentinel")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "🔍 App Search",
        "📈 Market Gap Analysis",
        "📊 Trending Apps",
        "💬 Review Sentiment",
        "🔮 Forecast & Predictions"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info(
    "AppMetrics Sentinel helps you research iOS/Android apps, "
    "analyze market gaps, and make data-driven decisions."
)


# Main content
if page == "🏠 Dashboard":
    st.markdown("<h1 class='main-header'>AppMetrics Sentinel Dashboard</h1>", unsafe_allow_html=True)

    st.markdown("### Quick Overview")

    # Top metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Apps Tracked",
            value="1,247",
            delta="+23 this week"
        )

    with col2:
        st.metric(
            label="Market Gaps Found",
            value="45",
            delta="+12"
        )

    with col3:
        st.metric(
            label="Avg Opportunity Score",
            value="72.5",
            delta="+5.2"
        )

    with col4:
        st.metric(
            label="Reports Generated",
            value="89",
            delta="+8"
        )

    st.markdown("---")

    # Recent activity
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("### 📈 Market Trends")

        # Sample trend data
        dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
        trend_data = pd.DataFrame({
            'Date': dates,
            'Downloads': [50000 + i * 1000 + (i % 7) * 5000 for i in range(30)],
            'Revenue': [25000 + i * 500 + (i % 7) * 2000 for i in range(30)]
        })

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=trend_data['Date'],
            y=trend_data['Downloads'],
            name='Downloads',
            line=dict(color='#667eea', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=trend_data['Date'],
            y=trend_data['Revenue'],
            name='Revenue',
            line=dict(color='#764ba2', width=3),
            yaxis='y2'
        ))

        fig.update_layout(
            title='30-Day Trend Overview',
            xaxis_title='Date',
            yaxis_title='Downloads',
            yaxis2=dict(title='Revenue ($)', overlaying='y', side='right'),
            hovermode='x unified',
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

    with col_right:
        st.markdown("### 🎯 Top Categories")

        category_data = pd.DataFrame({
            'Category': ['Productivity', 'Games', 'Social', 'Finance', 'Health'],
            'Apps': [234, 189, 156, 143, 98],
            'Avg Score': [75, 68, 82, 71, 79]
        })

        fig = px.bar(
            category_data,
            x='Apps',
            y='Category',
            color='Avg Score',
            orientation='h',
            color_continuous_scale='Viridis',
            title='Apps by Category'
        )
        fig.update_layout(height=400)

        st.plotly_chart(fig, use_container_width=True)


elif page == "🔍 App Search":
    st.markdown("<h1 class='main-header'>App Search & Discovery</h1>", unsafe_allow_html=True)

    # Search interface
    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        search_query = st.text_input("🔍 Search for apps", placeholder="e.g., fitness tracker, meditation app")

    with col2:
        platform = st.selectbox("Platform", ["ios", "android"])

    with col3:
        limit = st.number_input("Results", min_value=5, max_value=50, value=10)

    if st.button("Search Apps", type="primary"):
        if search_query:
            with st.spinner("Searching..."):
                results = post_api("/api/search", {
                    "query": search_query,
                    "platform": platform,
                    "limit": limit
                })

                if results:
                    st.success(f"Found {len(results)} apps")

                    # Display results
                    for app in results:
                        with st.expander(f"📱 {app['app_name']} - {app['developer']}"):
                            col_a, col_b, col_c = st.columns(3)

                            with col_a:
                                st.metric("Downloads", f"{app['downloads']:,}")
                                st.metric("Rating", f"⭐ {app['rating']:.1f}")

                            with col_b:
                                st.metric("Revenue", f"${app['revenue']:,.0f}")
                                st.metric("Reviews", f"{app['review_count']:,}")

                            with col_c:
                                st.metric("Retention", f"{app['retention_rate']:.1f}%")
                                st.metric("Growth", f"{app['growth_rate']:+.1f}%")

                            # Quick actions
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.button(f"📊 View Details", key=f"details_{app['app_id']}")
                            with col2:
                                st.button(f"🔮 Forecast", key=f"forecast_{app['app_id']}")
                            with col3:
                                st.button(f"💬 Reviews", key=f"reviews_{app['app_id']}")


elif page == "📈 Market Gap Analysis":
    st.markdown("<h1 class='main-header'>Market Gap Analysis</h1>", unsafe_allow_html=True)

    st.markdown("""
    Identify underserved niches and market opportunities. Our AI analyzes:
    - Competition levels
    - User satisfaction gaps
    - Keyword opportunities
    - Feature gaps
    """)

    col1, col2 = st.columns([2, 1])

    with col1:
        niche = st.text_input("🎯 Enter niche/category", placeholder="e.g., meditation, budgeting, fitness")

    with col2:
        min_downloads = st.number_input("Min Downloads", value=1000, step=1000)

    if st.button("Analyze Market Gap", type="primary"):
        if niche:
            with st.spinner("Analyzing market gaps..."):
                analysis = post_api("/api/gap-analysis", {
                    "niche": niche,
                    "min_downloads": min_downloads,
                    "max_competitors": 50
                })

                if analysis:
                    st.markdown("---")

                    # Opportunity score
                    st.markdown("### 🎯 Opportunity Score")
                    score = analysis['opportunity_score']

                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        fig = go.Figure(go.Indicator(
                            mode="gauge+number+delta",
                            value=score,
                            domain={'x': [0, 1], 'y': [0, 1]},
                            title={'text': "Opportunity Score"},
                            delta={'reference': 50},
                            gauge={
                                'axis': {'range': [None, 100]},
                                'bar': {'color': "darkblue"},
                                'steps': [
                                    {'range': [0, 33], 'color': "lightgray"},
                                    {'range': [33, 66], 'color': "gray"},
                                    {'range': [66, 100], 'color': "lightgreen"}
                                ],
                                'threshold': {
                                    'line': {'color': "red", 'width': 4},
                                    'thickness': 0.75,
                                    'value': 90
                                }
                            }
                        ))
                        fig.update_layout(height=300)
                        st.plotly_chart(fig, use_container_width=True)

                    # Market insights
                    st.markdown("### 📊 Market Insights")

                    col1, col2, col3, col4 = st.columns(4)

                    with col1:
                        st.metric("Apps Analyzed", analysis['total_apps_analyzed'])

                    with col2:
                        st.metric("Avg Downloads", f"{analysis['avg_downloads']:,}")

                    with col3:
                        st.metric("Avg Rating", f"{analysis['avg_rating']:.1f} ⭐")

                    with col4:
                        st.metric("Competition", analysis['competition_level'].upper())

                    # Recommendations
                    col_left, col_right = st.columns(2)

                    with col_left:
                        st.markdown("### 🔑 Underserved Keywords")
                        for kw in analysis['underserved_keywords']:
                            st.markdown(f"- `{kw}`")

                    with col_right:
                        st.markdown("### ✨ Recommended Features")
                        for feature in analysis['recommended_features']:
                            st.markdown(f"- {feature}")

                    # Weak competitors
                    st.markdown("### 🎯 Weak Competitors (Opportunities)")
                    if analysis['weak_competitors']:
                        weak_df = pd.DataFrame(analysis['weak_competitors'])
                        st.dataframe(weak_df, use_container_width=True)


elif page == "📊 Trending Apps":
    st.markdown("<h1 class='main-header'>Trending Apps</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        category = st.selectbox(
            "Category",
            ["All", "Productivity", "Games", "Social", "Finance", "Health & Fitness"]
        )

    with col2:
        platform = st.selectbox("Platform", ["ios", "android"], key="trending_platform")

    if st.button("Get Trending Apps", type="primary"):
        with st.spinner("Fetching trending apps..."):
            trending = fetch_api(
                "/api/trending",
                params={
                    "category": None if category == "All" else category,
                    "platform": platform,
                    "limit": 20
                }
            )

            if trending:
                # Create a styled dataframe
                df = pd.DataFrame(trending)

                st.markdown("### 🔥 Top Trending Apps")

                # Visualization
                fig = px.scatter(
                    df,
                    x='rank',
                    y='downloads_velocity',
                    size='rating',
                    color='rank_change',
                    hover_data=['app_name'],
                    color_continuous_scale='RdYlGn',
                    title='Trending Apps: Rank vs Download Velocity'
                )
                fig.update_layout(height=500)
                st.plotly_chart(fig, use_container_width=True)

                # Table view
                st.dataframe(
                    df[['rank', 'app_name', 'rating', 'downloads_velocity', 'rank_change']],
                    use_container_width=True
                )


elif page == "💬 Review Sentiment":
    st.markdown("<h1 class='main-header'>Review Sentiment Analysis</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        app_id = st.text_input("App ID", placeholder="e.g., com.example.app")

    with col2:
        platform = st.selectbox("Platform", ["ios", "android"], key="review_platform")

    sentiment_filter = st.selectbox(
        "Filter by sentiment",
        ["All", "Positive", "Neutral", "Negative"]
    )

    if st.button("Analyze Reviews", type="primary"):
        if app_id:
            with st.spinner("Analyzing reviews..."):
                reviews = fetch_api(
                    f"/api/apps/{app_id}/reviews",
                    params={
                        "platform": platform,
                        "limit": 100,
                        "sentiment": None if sentiment_filter == "All" else sentiment_filter.lower()
                    }
                )

                if reviews:
                    st.success(f"Analyzed {len(reviews)} reviews")

                    # Sentiment distribution
                    df = pd.DataFrame(reviews)

                    col1, col2 = st.columns(2)

                    with col1:
                        sentiment_counts = df['sentiment'].value_counts()
                        fig = px.pie(
                            values=sentiment_counts.values,
                            names=sentiment_counts.index,
                            title='Sentiment Distribution',
                            color_discrete_map={
                                'positive': '#00D084',
                                'neutral': '#FFC107',
                                'negative': '#FF5252'
                            }
                        )
                        st.plotly_chart(fig, use_container_width=True)

                    with col2:
                        rating_counts = df['rating'].value_counts().sort_index()
                        fig = px.bar(
                            x=rating_counts.index,
                            y=rating_counts.values,
                            title='Rating Distribution',
                            labels={'x': 'Rating', 'y': 'Count'}
                        )
                        st.plotly_chart(fig, use_container_width=True)

                    # Review samples
                    st.markdown("### Sample Reviews")

                    for _, review in df.head(10).iterrows():
                        sentiment_emoji = {
                            'positive': '😊',
                            'neutral': '😐',
                            'negative': '😞'
                        }

                        with st.expander(f"{sentiment_emoji[review['sentiment']]} {review['title']} - {'⭐' * review['rating']}"):
                            st.write(review['content'])
                            st.caption(f"Score: {review['sentiment_score']:.2f} | Topics: {', '.join(review['key_topics'])}")


elif page == "🔮 Forecast & Predictions":
    st.markdown("<h1 class='main-header'>Forecast & Predictions</h1>", unsafe_allow_html=True)

    st.markdown("Predict future app performance using machine learning models.")

    col1, col2, col3 = st.columns(3)

    with col1:
        app_id = st.text_input("App ID", placeholder="e.g., com.example.app", key="forecast_app_id")

    with col2:
        platform = st.selectbox("Platform", ["ios", "android"], key="forecast_platform")

    with col3:
        forecast_days = st.slider("Forecast Days", 7, 90, 30)

    if st.button("Generate Forecast", type="primary"):
        if app_id:
            with st.spinner("Generating forecast..."):
                forecast = post_api(
                    f"/api/forecast/{app_id}",
                    params={
                        "platform": platform,
                        "forecast_days": forecast_days
                    }
                )

                if forecast and 'predictions' in forecast:
                    st.success("Forecast generated successfully!")

                    # Convert to DataFrame
                    df = pd.DataFrame(forecast['predictions'])
                    df['date'] = pd.to_datetime(df['date'])

                    # Plot forecast
                    fig = go.Figure()

                    fig.add_trace(go.Scatter(
                        x=df['date'],
                        y=df['predicted_downloads'],
                        name='Predicted Downloads',
                        line=dict(color='#667eea', width=3)
                    ))

                    fig.add_trace(go.Scatter(
                        x=df['date'].tolist() + df['date'].tolist()[::-1],
                        y=df['upper_bound'].tolist() + df['lower_bound'].tolist()[::-1],
                        fill='toself',
                        fillcolor='rgba(102, 126, 234, 0.2)',
                        line=dict(color='rgba(255,255,255,0)'),
                        name='Confidence Interval'
                    ))

                    fig.update_layout(
                        title=f'{forecast_days}-Day Download Forecast',
                        xaxis_title='Date',
                        yaxis_title='Downloads',
                        hovermode='x unified',
                        height=500
                    )

                    st.plotly_chart(fig, use_container_width=True)

                    # Show data table
                    with st.expander("📋 View Forecast Data"):
                        st.dataframe(df, use_container_width=True)

                    # Export options
                    st.markdown("### 💾 Export Forecast")
                    col1, col2, col3 = st.columns(3)

                    with col1:
                        csv = df.to_csv(index=False)
                        st.download_button(
                            "Download CSV",
                            csv,
                            "forecast.csv",
                            "text/csv",
                            key='download-csv'
                        )

                    with col2:
                        json_data = df.to_json(orient='records', date_format='iso')
                        st.download_button(
                            "Download JSON",
                            json_data,
                            "forecast.json",
                            "application/json",
                            key='download-json'
                        )


# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### 🚀 Quick Actions")
if st.sidebar.button("Export All Data"):
    st.sidebar.success("Export initiated!")

if st.sidebar.button("Generate Report"):
    st.sidebar.success("Report generated!")

st.sidebar.markdown("---")
st.sidebar.caption("AppMetrics Sentinel v1.0.0")
st.sidebar.caption("Built with Streamlit + FastAPI")
