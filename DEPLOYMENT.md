# Deployment Guide

## Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose installed

### Steps

1. **Build the Docker image**
```bash
docker build -t personal-health-coach .
```

2. **Run with docker-compose**
```bash
docker-compose up -d
```

3. **Verify deployment**
```bash
curl http://localhost:8000/
```

### Environment Configuration

Create a `.env` file with:
```bash
FITBIT_CLIENT_ID=your_id
FITBIT_CLIENT_SECRET=your_secret
APPLE_HEALTH_API_KEY=your_key
OPENAI_API_KEY=your_key
DEBUG_MODE=True
```

## Cloud Deployment

### AWS EC2

1. Launch an EC2 instance (Ubuntu 20.04)
2. SSH into the instance
3. Clone the repository
4. Run setup:

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install python3.10 python3-pip docker.io -y

# Clone repo and setup
git clone <repo-url>
cd personal-health-coach
pip install -r requirements.txt

# Run with gunicorn (production)
gunicorn -w 4 -b 0.0.0.0:8000 -k uvicorn.workers.UvicornWorker main:app
```

### Heroku Deployment

1. Install Heroku CLI
2. Create Procfile:

```
web: gunicorn -w 4 -b 0.0.0.0:$PORT -k uvicorn.workers.UvicornWorker main:app
```

3. Deploy:

```bash
heroku login
heroku create personal-health-coach
git push heroku main
```

### Google Cloud Run

```bash
# Build and push
gcloud builds submit --tag gcr.io/PROJECT_ID/health-coach

# Deploy
gcloud run deploy health-coach \
  --image gcr.io/PROJECT_ID/health-coach \
  --platform managed \
  --region us-central1 \
  --memory 512Mi
```

## Monitoring

### Health Checks
```bash
# Check API health
curl http://localhost:8000/

# Check API documentation
curl http://localhost:8000/docs
```

### Logging

```bash
# View docker logs
docker-compose logs -f health-coach-api

# View application logs
tail -f app.log
```

### Performance Monitoring

Implement with monitoring tools:
- Prometheus (metrics)
- Grafana (visualization)
- ELK Stack (logging)

## Scaling

### Horizontal Scaling

```bash
# Scale containers
docker-compose up -d --scale health-coach-api=3
```

### Load Balancing

Use Nginx or HAProxy:

```nginx
upstream health_coach {
    server localhost:8001;
    server localhost:8002;
    server localhost:8003;
}

server {
    listen 80;
    
    location / {
        proxy_pass http://health_coach;
    }
}
```

## Database Backup

```bash
# Backup health data
python -m scripts.backup_data

# Restore from backup
python -m scripts.restore_data backup_file.json
```

## Updates and Maintenance

### Rolling Updates

```bash
# Stop old container
docker-compose stop health-coach-api

# Update code
git pull origin main

# Rebuild and start
docker-compose up -d --build
```

### Database Migrations

```bash
# Run migrations
python -m alembic upgrade head
```

## Security

### SSL/TLS

```bash
# Generate certificate
certbot certonly --standalone -d yourdomain.com

# Update docker-compose to use certificate
```

### API Key Protection

- Store API keys in environment variables
- Use AWS Secrets Manager or similar
- Rotate keys regularly

## Troubleshooting

### Container won't start
```bash
# Check logs
docker logs <container-id>

# Rebuild
docker-compose down
docker-compose build --no-cache
docker-compose up
```

### Port already in use
```bash
# Find process using port
lsof -i :8000

# Change port in docker-compose.yml
ports:
  - "8001:8000"
```

### Memory issues
```bash
# Increase docker memory limit
# In docker-compose.yml:
services:
  health-coach-api:
    mem_limit: 1g
```
