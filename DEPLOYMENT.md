# 🚀 Agora Deployment Guide

## Table of Contents
- [Railway Deployment](#railway-deployment)
- [Environment Variables](#environment-variables)
- [Local Development](#local-development)
- [Production Checklist](#production-checklist)

---

## Railway Deployment

### Prerequisites
1. Railway account (https://railway.app/)
2. GitHub account with repository access
3. API keys for AI providers (Anthropic, OpenAI, etc.)

### Step-by-Step Deployment

#### 1. Create New Project on Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize project
cd D:/my-projects/agora
railway init
```

#### 2. Add Services
```bash
# Add PostgreSQL
railway add postgres

# Add Redis
railway add redis

# Deploy API
railway up

# Deploy Web
railway up --service agora-web
```

#### 3. Configure Environment Variables
In Railway dashboard, add these variables:

**Required:**
```
DATABASE_URL = (Automatically set by Railway)
REDIS_URL = (Automatically set by Railway)
ANTHROPIC_API_KEY = sk-ant-your-key-here
OPENAI_API_KEY = sk-your-key-here
```

**Optional:**
```
GITHUB_TOKEN = ghp_your_github_token
LOG_LEVEL = INFO
```

#### 4. Deploy
```bash
# Trigger deployment
railway up

# Check status
railway status

# View logs
railway logs
```

#### 5. Verify Deployment
```bash
# Health check
curl https://agora-api.railway.app/health

# Should return:
# {"status":"ok","app":"AGORA API","agents":3}
```

---

## Environment Variables

### AI Provider Keys

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes | Claude API key |
| `OPENAI_API_KEY` | Yes | GPT/Codex API key |
| `OPENROUTER_API_KEY` | No | OpenRouter for more models |
| `ZHIPU_API_KEY` | No | Zhipu AI for Chinese models |
| `DEEPSEEK_API_KEY` | No | DeepSeek models |

### Database & Cache

| Variable | Required | Description |
|----------|----------|-------------|
| `DATABASE_URL` | Yes | PostgreSQL connection string |
| `REDIS_URL` | Yes | Redis connection string |

### Application Settings

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_NAME` | AGORA | Application name |
| `DEBUG` | false | Enable debug mode |
| `LOG_LEVEL` | INFO | Logging level |
| `API_CORS_ORIGINS` | * | CORS allowed origins |
| `MAX_TURNS_PER_SESSION` | 20 | Max agent turns per session |

---

## Local Development

### Using Docker Compose
```bash
# Start all services
docker compose up -d

# View logs
docker compose logs -f

# Stop services
docker compose down
```

### Manual Setup

#### 1. Install Dependencies
```bash
# Backend
cd apps/api
pip install -r requirements.txt

# Frontend
cd apps/web
npm install
```

#### 2. Configure Environment
```bash
# Copy example env file
cp .env.example .env

# Edit with your values
nano .env
```

#### 3. Start Services
```bash
# Backend (Terminal 1)
cd apps/api
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Frontend (Terminal 2)
cd apps/web
npm run dev
```

---

## Production Checklist

### Security
- [ ] Change all default passwords
- [ ] Set `DEBUG=false`
- [ ] Configure proper CORS origins
- [ ] Use strong `SECRET_KEY`
- [ ] Enable HTTPS
- [ ] Set up database backups

### Performance
- [ ] Configure multiple workers (recommended: 4-8)
- [ ] Enable Redis caching
- [ ] Set up CDN for static assets
- [ ] Configure database connection pooling
- [ ] Enable gzip compression

### Monitoring
- [ ] Set up error tracking (Sentry)
- [ ] Configure logging aggregation
- [ ] Set up uptime monitoring
- [ ] Configure alerts for failures

### Scaling
- [ ] Configure auto-scaling rules
- [ ] Set up load balancing
- [ ] Configure database read replicas
- [ ] Set up Redis cluster for high availability

---

## Troubleshooting

### Common Issues

#### 1. Database Connection Error
```
Error: connection to server at "localhost", port 5432 failed
```
**Solution:** Check that PostgreSQL is running and DATABASE_URL is correct.

#### 2. Redis Connection Error
```
Error: Error connecting to Redis
```
**Solution:** Verify Redis is running and REDIS_URL is correct.

#### 3. API Key Errors
```
Error: 401 Unauthorized
```
**Solution:** Verify API keys are valid and have sufficient credits.

#### 4. Module Import Errors
```
ModuleNotFoundError: No module named 'packages'
```
**Solution:** Ensure PYTHONPATH includes `/app` directory.

### Getting Help

- Check logs: `railway logs`
- Review documentation: `docs/`
- Open an issue: GitHub Issues
- Join discussion: GitHub Discussions

---

## Maintenance

### Regular Tasks
- Update dependencies monthly
- Review and rotate API keys
- Check database storage usage
- Monitor error rates
- Review performance metrics

### Updates
```bash
# Pull latest changes
git pull origin main

# Update dependencies
pip install -r requirements.txt --upgrade

# Redeploy
railway up
```

---

## Costs

### Estimated Monthly Costs (Railway)

| Service | Plan | Cost |
|---------|------|------|
| API | Starter | $5/month |
| Web | Starter | $5/month |
| PostgreSQL | Starter | $5/month |
| Redis | Starter | $5/month |

**Total: ~$20/month** for basic setup

Scale as needed with higher plans.

---

**Last Updated:** 2026-03-26
**Version:** 0.2.0
