# Quick Start Guide

## 5-Minute Setup

### 1. Get Gemini API Key
- Visit https://makersuite.google.com/app/apikey
- Click "Get API Key"
- Copy your API key

### 2. Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Requirements
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Gemini API key:
# GEMINI_API_KEY=your_api_key_here
```

### 5. Run the Application
```bash
python main.py
```

### 6. Access the Application
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Dashboard**: http://localhost:8000/dashboard

## Quick Test

### Register a User
```bash
curl -X POST "http://localhost:8000/api/v1/user/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "age": 30,
    "gender": "male",
    "weight_kg": 75,
    "height_cm": 180
  }'
```

### Get Daily Summary (Replace USER_ID with actual ID)
```bash
curl "http://localhost:8000/api/v1/health/daily-summary?user_id=USER_ID"
```

### Create a Goal
```bash
curl -X POST "http://localhost:8000/api/v1/goals/create?user_id=USER_ID" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "STEPS",
    "title": "Daily Steps",
    "description": "Walk 10,000 steps daily",
    "target": 10000,
    "priority": "high"
  }'
```

## Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_agents.py -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html
```

## Common Issues

### Issue: ModuleNotFoundError
**Solution**: Ensure virtual environment is activated and requirements are installed
```bash
pip install -r requirements.txt
```

### Issue: Port 8000 already in use
**Solution**: Use a different port
```bash
python main.py --port 8001
```

### Issue: API keys not working
**Solution**: Check .env file and ensure keys are correctly configured

## Next Steps

1. **Connect Wearables**: Use /api/v1/wearable endpoints
2. **Log Health Data**: Use /api/v1/*/log-* endpoints
3. **Set Goals**: Create goals in /api/v1/goals
4. **Get Recommendations**: View recommendations on dashboard
5. **Prepare Doctor Visit**: Use /api/v1/doctor/visit-prep

## Documentation

- Full documentation: See [README.md](README.md)
- API reference: http://localhost:8000/docs
- Configuration: See [config.py](config.py)

## Support

For help, check:
- [README.md](README.md) - Full documentation
- [config.py](config.py) - Configuration options
- Tests in [tests/](tests/) - Usage examples
