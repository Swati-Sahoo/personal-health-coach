# Personal Health Coach AI Documentation

## Overview

Personal Health Coach AI is a production-ready health monitoring system that leverages AI-powered agents, wearable integrations, advanced data compression, and machine learning to deliver actionable health insights and personalized recommendations.

## Key Features
- Multi-Agent Architecture: Nutrition, Exercise, Sleep
- Wearable Integration: Fitbit, Apple Health, Google Fit
- ScaleDown Compression: 80% data reduction
- Anomaly Detection: Statistical health concern analysis
- Goal Framework: Goal setting and progress tracking
- Health Dashboard: Real-time metrics visualization
- Doctor Visit Prep: Automated health summaries

## Technical Architecture

```
personal-health-coach/
├── src/
│   ├── agents/              # Health recommendation agents
│   ├── apis/                # Wearable API integrations
│   ├── models/              # Data models
│   └── utils/               # Utilities & algorithms
├── dashboard/               # Web dashboard
├── tests/                   # Test suite
├── main.py                  # FastAPI application
├── config.py                # Configuration
└── requirements.txt         # Dependencies
```

## API Endpoints

- Health Status: `/`, `/api/v1/health/daily-summary`
- Nutrition: `/api/v1/nutrition/recommendations`, `/api/v1/nutrition/log-meal`, `/api/v1/nutrition/meal-plan`
- Exercise: `/api/v1/exercise/recommendations`, `/api/v1/exercise/workout-plan`, `/api/v1/exercise/log-activity`
- Sleep: `/api/v1/sleep/recommendations`, `/api/v1/sleep/log-sleep`, `/api/v1/sleep/sleep-analysis`
- Goals: `/api/v1/goals/create`, `/api/v1/goals/all`, `/api/v1/goals/{id}`
- Data Management: `/api/v1/data/compress-history`, `/api/v1/anomalies/detect`, `/api/v1/doctor/visit-prep`
- Wearable Integration: `/api/v1/wearable/fitbit/connect`, `/api/v1/wearable/apple-health/connect`, `/api/v1/wearable/data/sync`
- User Management: `/api/v1/user/register`, `/api/v1/user/{id}/profile`

## Installation & Setup

### Prerequisites
- Python 3.8+
- Virtual environment (venv)
- Google Gemini API key
- Required packages in requirements.txt

### Setup Steps
1. Get Gemini API Key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment:
   ```bash
   cp .env.example .env
   # Add your Gemini API key to .env
   ```
5. Run application:
   ```bash
   python main.py
   ```

## Usage Examples
- Register user, get daily summary, create goals, get meal plans via API
- Use dashboard at `http://localhost:8000/dashboard` for real-time metrics

## Core Modules
- `src/agents/health_agents.py`: AI-powered health agents
- `src/apis/wearable_api.py`: Wearable device integration
- `src/models/health_models.py`: Data models
- `src/utils/scaledown_compression.py`: Data compression
- `src/utils/anomaly_detection.py`: Anomaly detection
- `src/utils/goal_framework.py`: Goal management
- `dashboard/app.py`: Web dashboard
- `tests/`: Test suite

## Contribution
- Fork repo, create feature branch, submit PR
- Follow conventional commit messages
- Add tests and documentation for new features

## Deployment
- See DEPLOYMENT.md for AWS, GCP, Heroku instructions
- Docker and Docker Compose supported
- Gunicorn for production API

## Support
- Open issues or contact maintainers

## License
MIT License

## Acknowledgments
- Google Gemini API, FastAPI, scikit-learn, pandas, NumPy

---
**Last Updated**: February 2026
**Version**: 1.0.0
**Status**: Production Ready
