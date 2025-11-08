# 🚀 Deployment Guide

This guide covers deploying AppMetrics Sentinel to various cloud platforms.

---

## Quick Deploy Options

### 🚂 Railway (Recommended - Easiest)

Railway offers the simplest deployment with automatic HTTPS and domain.

**Steps:**

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo>
   git push -u origin main
   ```

2. **Deploy on Railway**
   - Go to [Railway.app](https://railway.app)
   - Click "New Project" → "Deploy from GitHub"
   - Select your repository
   - Railway will auto-detect Dockerfile

3. **Configure Services**

   Create two services:

   **Backend Service:**
   - Build Command: `docker build -f Dockerfile.backend -t backend .`
   - Start Command: Auto-detected from Dockerfile
   - Port: 8000
   - Add environment variables:
     - `SECRET_KEY`: Your secret key
     - `API_KEY`: Your API key

   **Frontend Service:**
   - Build Command: `docker build -f Dockerfile.frontend -t frontend .`
   - Start Command: Auto-detected from Dockerfile
   - Port: 8501
   - Add environment variables:
     - `API_BASE_URL`: `https://your-backend-url.railway.app`

4. **Access Your App**
   - Frontend: `https://your-frontend.railway.app`
   - Backend: `https://your-backend.railway.app`

**Cost:** ~$5-10/month for both services

---

### 🎈 Heroku

**Backend Deployment:**

1. **Create `Procfile` for backend:**
   ```
   web: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
   ```

2. **Deploy:**
   ```bash
   heroku login
   heroku create appmetrics-backend
   heroku config:set SECRET_KEY=your_secret_key
   git push heroku main
   ```

**Frontend Deployment:**

1. **Create `Procfile` for frontend:**
   ```
   web: streamlit run frontend/app.py --server.port $PORT
   ```

2. **Deploy:**
   ```bash
   heroku create appmetrics-frontend
   heroku config:set API_BASE_URL=https://appmetrics-backend.herokuapp.com
   git push heroku main
   ```

**Cost:** Free tier available, ~$7/month for hobby tier

---

### 🎯 Render

**Steps:**

1. **Create `render.yaml`:**
   ```yaml
   services:
     - type: web
       name: appmetrics-backend
       env: docker
       dockerfilePath: ./Dockerfile.backend
       envVars:
         - key: SECRET_KEY
           generateValue: true

     - type: web
       name: appmetrics-frontend
       env: docker
       dockerfilePath: ./Dockerfile.frontend
       envVars:
         - key: API_BASE_URL
           value: https://appmetrics-backend.onrender.com
   ```

2. **Deploy:**
   - Go to [Render.com](https://render.com)
   - New → Blueprint
   - Connect GitHub repository
   - Render auto-deploys based on `render.yaml`

**Cost:** Free tier available with limitations

---

### ☁️ AWS (Advanced)

**Using ECS + Fargate:**

1. **Build and Push Docker Images:**
   ```bash
   # Login to ECR
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

   # Build images
   docker build -f Dockerfile.backend -t appmetrics-backend .
   docker build -f Dockerfile.frontend -t appmetrics-frontend .

   # Tag images
   docker tag appmetrics-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/appmetrics-backend:latest
   docker tag appmetrics-frontend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/appmetrics-frontend:latest

   # Push images
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/appmetrics-backend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/appmetrics-frontend:latest
   ```

2. **Create ECS Task Definitions and Services**
   - Use AWS Console or CloudFormation
   - Configure load balancer for both services
   - Set environment variables

**Cost:** Variable, ~$30-50/month for basic setup

---

### 🌊 DigitalOcean App Platform

**Steps:**

1. **Connect GitHub Repository**
2. **Configure Services:**
   - Backend: Dockerfile = `Dockerfile.backend`, Port = 8000
   - Frontend: Dockerfile = `Dockerfile.frontend`, Port = 8501
3. **Set Environment Variables**
4. **Deploy**

**Cost:** $12/month per service (~$24 total)

---

## Environment Variables for Production

Required environment variables:

```env
# Security
SECRET_KEY=<generate-strong-random-key>
API_KEY=<your-api-key>

# External APIs (if using production integrations)
APPTWEAK_API_KEY=<your-key>
YOUTUBE_API_KEY=<your-key>
TWITTER_BEARER_TOKEN=<your-token>

# Database (optional)
DATABASE_URL=postgresql://user:pass@host:5432/db

# Redis (optional)
REDIS_URL=redis://host:6379

# CORS
ALLOWED_ORIGINS=https://your-frontend-domain.com
```

---

## Docker Compose Deployment (VPS)

If deploying to your own VPS (DigitalOcean Droplet, AWS EC2, etc.):

**1. Install Docker on VPS:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
sudo apt install docker-compose
```

**2. Transfer Files:**
```bash
# Clone repository
git clone <your-repo>
cd appmetrics-sentinel
```

**3. Configure Environment:**
```bash
cp .env.example .env
# Edit .env with production values
nano .env
```

**4. Deploy:**
```bash
docker-compose up -d
```

**5. Set up Nginx Reverse Proxy:**
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}

server {
    listen 80;
    server_name api.your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

**6. Enable HTTPS with Let's Encrypt:**
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com -d api.your-domain.com
```

---

## CI/CD with GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.12'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest tests/ -v

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Railway
        run: |
          # Add your deployment commands here
          echo "Deploying to production..."
```

---

## Performance Optimization

### Enable Redis Caching

1. **Add Redis to docker-compose.yml** (already included)

2. **Update backend code:**
   ```python
   import redis

   redis_client = redis.from_url(os.getenv('REDIS_URL', 'redis://localhost:6379'))

   # Cache API responses
   @app.get("/api/apps/{app_id}/metrics")
   async def get_metrics(app_id: str):
       cache_key = f"metrics:{app_id}"
       cached = redis_client.get(cache_key)

       if cached:
           return json.loads(cached)

       # Fetch data...
       redis_client.setex(cache_key, 3600, json.dumps(data))
       return data
   ```

### Add CDN for Static Assets

Use Cloudflare or AWS CloudFront to cache static assets.

---

## Monitoring & Logging

### Add Application Monitoring

**Sentry for Error Tracking:**
```bash
pip install sentry-sdk
```

```python
import sentry_sdk
sentry_sdk.init(dsn="your-sentry-dsn")
```

**Prometheus for Metrics:**
```bash
pip install prometheus-fastapi-instrumentator
```

```python
from prometheus_fastapi_instrumentator import Instrumentator

Instrumentator().instrument(app).expose(app)
```

---

## Scaling Strategies

### Horizontal Scaling

- Deploy multiple backend instances behind a load balancer
- Use Redis for shared session state
- Implement database connection pooling

### Vertical Scaling

- Increase CPU/memory allocation
- Optimize database queries
- Add caching layer

---

## Troubleshooting

### Common Issues

**1. Frontend can't connect to backend**
- Ensure `API_BASE_URL` environment variable is set correctly
- Check CORS settings in backend

**2. Docker build fails**
- Verify Python version (3.12+)
- Check requirements.txt for conflicting dependencies

**3. Tests failing in CI/CD**
- Ensure all test dependencies are in requirements.txt
- Check for environment-specific issues

---

## Cost Comparison

| Platform | Free Tier | Paid (Basic) | Notes |
|----------|-----------|--------------|-------|
| Railway | 500 hrs/month | ~$10/month | Easiest setup |
| Heroku | Limited | $7-25/month | Good for startups |
| Render | Yes | $7-25/month | Good free tier |
| DigitalOcean | No | $24/month | Predictable pricing |
| AWS | 12 months | Variable | Most flexible |

---

## Next Steps After Deployment

1. ✅ Set up custom domain
2. ✅ Enable HTTPS
3. ✅ Configure monitoring
4. ✅ Set up automated backups
5. ✅ Implement rate limiting
6. ✅ Add user analytics
7. ✅ Set up CI/CD pipeline

---

**Need help?** Open an issue on GitHub or contact support.
