"""Configuration settings for Health Monitoring Agent"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
FITBIT_CLIENT_ID = os.getenv("FITBIT_CLIENT_ID", "")
FITBIT_CLIENT_SECRET = os.getenv("FITBIT_CLIENT_SECRET", "")
APPLE_HEALTH_API_KEY = os.getenv("APPLE_HEALTH_API_KEY", "")

# AI Configuration (Gemini)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "GEMINI_API_KEY")

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///health_data.db")

# ScaleDown Configuration
SCALEDOWN_COMPRESSION_RATIO = 0.2  # Compress to 20% of original (80% compression)
HEALTH_HISTORY_MONTHS = 12

# Server Configuration
FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))
DEBUG_MODE = os.getenv("DEBUG_MODE", "True").lower() == "true"

# Agent Configuration
AGENT_MODEL = os.getenv("AGENT_MODEL", "gemini-pro")
MAX_RECOMMENDATION_COUNT = 5
DAILY_GOAL_STEPS = 10000
DAILY_GOAL_CALORIES = 2000
DAILY_GOAL_WATER = 8  # liters
DAILY_GOAL_SLEEP = 8  # hours

# Anomaly Detection
ANOMALY_THRESHOLD = 2.5  # Standard deviations from mean
MIN_DATA_POINTS_FOR_ANOMALY = 7

print("Configuration loaded successfully")
