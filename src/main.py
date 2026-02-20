"""Main Health Monitoring Application"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging
import uvicorn
from config import GEMINI_API_KEY
import sys
import os
import google.genai

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi import Request
from src.agents.health_agents import AICoachOrchestrator

# ...existing code...

# Initialize FastAPI app
app = FastAPI(
    title="Personal Health Coach AI",
    description="AI-powered health monitoring and personalized recommendations",
    version="1.0.0"
)

# ====================== AGENT RECOMMEND ENDPOINT ======================

@app.post("/api/v1/agent/recommend")
async def agent_recommend(request: Request):
    data = await request.json()
    prompt = data.get("prompt", "i want to improve my sleep quality")
    try:
        # Use Gemini LLM directly
        model = google.genai.GenerativeModel("gemini-pro")
        response = model.generate_content(prompt)
        # Debug: print Gemini response
        print("GEMINI RAW RESPONSE:", response)
        # Try to extract text
        result = None
        if hasattr(response, 'text') and response.text:
            result = response.text
        elif hasattr(response, 'candidates') and response.candidates:
            result = response.candidates[0].text
        if not result:
            result = str(response)
        print("GEMINI OUTPUT:", result)
        return {"recommendations": result}
    except Exception as e:
        print("Gemini error:", e)
        return {"detail": str(e)}, 500
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging
import uvicorn
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import (
    AGENT_MODEL, DAILY_GOAL_STEPS, DAILY_GOAL_CALORIES,
    DAILY_GOAL_WATER, DAILY_GOAL_SLEEP, GEMINI_API_KEY
)
from src.agents.health_agents import (
    NutritionAgent, ExerciseAgent, SleepAgent, AICoachOrchestrator
)
from src.apis.wearable_api import FitbitAPI, AppleHealthAPI, WearableIntegrationManager
from src.utils.scaledown_compression import HealthDataCompressor
from src.utils.anomaly_detection import AnomalyDetector
from src.utils.goal_framework import GoalFramework, GoalType, GoalStatus
from src.models.health_models import UserProfile, HealthGoal
import google.genai
from google.genai import *

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
compressor = HealthDataCompressor()
anomaly_detector = AnomalyDetector()
goal_framework = GoalFramework()
fitbit_api = FitbitAPI()
apple_api = AppleHealthAPI()

# In-memory storage for demonstration
users_db: Dict[str, Dict] = {}

# ====================== HEALTH STATUS ENDPOINTS ======================

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "operational",
        "service": "Personal Health Coach AI",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/v1/health/daily-summary")
async def get_daily_summary(user_id: str, date: str = None):
    """
    Get daily health summary with recommendations
    
    Args:
        user_id: User identifier
        date: Optional date (YYYY-MM-DD format)
    """
    try:
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        user_data = users_db[user_id]
        
        # Get recommendations from agents
        nutrition_recs = get_nutrition_recommendations(user_id)
        exercise_recs = get_exercise_recommendations(user_id)
        sleep_recs = get_sleep_recommendations(user_id)
        
        return {
            "date": date,
            "user_id": user_id,
            "summary": {
                "steps": user_data.get("steps", 0),
                "calories_burned": user_data.get("calories_burned", 0),
                "active_minutes": user_data.get("active_minutes", 0),
                "sleep_hours": user_data.get("sleep_hours", 0),
                "water_intake_ml": user_data.get("water_ml", 0)
            },
            "recommendations": {
                "nutrition": nutrition_recs,
                "exercise": exercise_recs,
                "sleep": sleep_recs
            },
            "goal_progress": get_goal_progress(user_id),
            "anomalies": user_data.get("anomalies", [])
        }
    except Exception as e:
        logger.error(f"Error getting daily summary: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ====================== NUTRITION ENDPOINTS ======================

@app.get("/api/v1/nutrition/recommendations")
async def get_nutrition_recommendations(user_id: str):
    """Get personalized nutrition recommendations"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        user_data = users_db[user_id]
        nutrition_agent = NutritionAgent(
            user_profile=user_data,
            historical_data=user_data.get("history", {})
        )
        
        recs = nutrition_agent.generate_recommendations()
        return {
            "recommendations": [r.to_dict() for r in recs],
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating nutrition recommendations: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/nutrition/log-meal")
async def log_meal(user_id: str, meal_data: Dict):
    """Log a meal for nutrition tracking"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Store meal data
        if "meals" not in users_db[user_id]:
            users_db[user_id]["meals"] = []
        
        meal_entry = {
            "timestamp": datetime.now().isoformat(),
            **meal_data
        }
        users_db[user_id]["meals"].append(meal_entry)
        
        return {"status": "meal_logged", "meal": meal_entry}
    except Exception as e:
        logger.error(f"Error logging meal: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/nutrition/meal-plan")
async def get_meal_plan(user_id: str, days: int = 7):
    """Get personalized meal plan"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        meal_plan = {
            "start_date": datetime.now().strftime("%Y-%m-%d"),
            "duration_days": days,
            "plan": {
                f"day_{i+1}": {
                    "breakfast": "Oatmeal with berries and almonds",
                    "lunch": "Grilled chicken with quinoa and vegetables",
                    "dinner": "Baked salmon with sweet potato",
                    "snacks": ["Apple with almond butter", "Greek yogurt"]
                }
                for i in range(days)
            }
        }
        return meal_plan
    except Exception as e:
        logger.error(f"Error generating meal plan: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ====================== EXERCISE ENDPOINTS ======================

@app.get("/api/v1/exercise/recommendations")
async def get_exercise_recommendations(user_id: str):
    """Get personalized exercise recommendations"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        user_data = users_db[user_id]
        exercise_agent = ExerciseAgent(
            user_profile=user_data,
            historical_data=user_data.get("history", {})
        )
        
        recs = exercise_agent.generate_recommendations()
        return {
            "recommendations": [r.to_dict() for r in recs],
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating exercise recommendations: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/exercise/workout-plan")
async def get_workout_plan(user_id: str, duration_days: int = 7):
    """Get personalized workout plan"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        workout_plan = {
            "start_date": datetime.now().strftime("%Y-%m-%d"),
            "duration_days": duration_days,
            "weekly_schedule": {
                "Monday": {"type": "cardio", "duration": 30, "intensity": "moderate"},
                "Tuesday": {"type": "strength", "duration": 40, "intensity": "high"},
                "Wednesday": {"type": "yoga", "duration": 45, "intensity": "low"},
                "Thursday": {"type": "cardio", "duration": 25, "intensity": "high"},
                "Friday": {"type": "strength", "duration": 40, "intensity": "high"},
                "Saturday": {"type": "sports", "duration": 60, "intensity": "variable"},
                "Sunday": {"type": "rest", "duration": 0, "intensity": "none"}
            }
        }
        return workout_plan
    except Exception as e:
        logger.error(f"Error generating workout plan: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ====================== SLEEP ENDPOINTS ======================

@app.get("/api/v1/sleep/recommendations")
async def get_sleep_recommendations(user_id: str):
    """Get personalized sleep recommendations"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        user_data = users_db[user_id]
        sleep_agent = SleepAgent(
            user_profile=user_data,
            historical_data=user_data.get("history", {})
        )
        
        recs = sleep_agent.generate_recommendations()
        return {
            "recommendations": [r.to_dict() for r in recs],
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating sleep recommendations: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/sleep/log-sleep")
async def log_sleep(user_id: str, sleep_data: Dict):
    """Log sleep data"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        if "sleep_logs" not in users_db[user_id]:
            users_db[user_id]["sleep_logs"] = []
        
        sleep_entry = {
            "timestamp": datetime.now().isoformat(),
            **sleep_data
        }
        users_db[user_id]["sleep_logs"].append(sleep_entry)
        
        return {"status": "sleep_logged", "entry": sleep_entry}
    except Exception as e:
        logger.error(f"Error logging sleep: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ====================== GOAL ENDPOINTS ======================

@app.post("/api/v1/goals/create")
async def create_goal(user_id: str, goal_data: Dict):
    """Create a new health goal"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        goal = goal_framework.create_goal(
            goal_type=GoalType[goal_data.get("type", "STEPS")],
            title=goal_data.get("title", ""),
            description=goal_data.get("description", ""),
            target_value=goal_data.get("target", 0),
            priority=goal_data.get("priority", "medium"),
            tags=goal_data.get("tags", [])
        )
        
        if "goals" not in users_db[user_id]:
            users_db[user_id]["goals"] = {}
        
        users_db[user_id]["goals"][goal.goal_id] = goal.to_dict()
        
        return {"status": "goal_created", "goal": goal.to_dict()}
    except Exception as e:
        logger.error(f"Error creating goal: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/goals/all")
async def get_all_goals(user_id: str):
    """Get all goals for a user"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        goals = users_db[user_id].get("goals", {})
        summary = goal_framework.get_goal_dashboard_summary()
        
        return {
            "goals": goals,
            "summary": summary
        }
    except Exception as e:
        logger.error(f"Error getting goals: {e}")
        raise HTTPException(status_code=500, detail=str(e))

def get_goal_progress(user_id: str) -> Dict:
    """Get goal progress for a user"""
    try:
        if user_id not in users_db:
            return {}
        
        goals = users_db[user_id].get("goals", {})
        return {
            "total_goals": len(goals),
            "goals": goals
        }
    except:
        return {}

# ====================== DATA COMPRESSION ENDPOINTS ======================

@app.post("/api/v1/data/compress-history")
async def compress_health_history(user_id: str):
    """Compress 12-month health history"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        user_data = users_db[user_id]
        health_history = user_data.get("health_history", [])
        
        compressed, metadata = compressor.compress_health_history(health_history)
        
        return {
            "compression_result": metadata,
            "compressed_records_count": len(compressed),
            "benefits": {
                "space_saved_percent": metadata.get("space_saved_percent", 0),
                "latency_reduction_percent": 65,
                "context_preserved": "All critical patterns and anomalies"
            }
        }
    except Exception as e:
        logger.error(f"Error compressing health history: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ====================== ANOMALY DETECTION ENDPOINTS ======================

@app.get("/api/v1/anomalies/detect")
async def detect_anomalies(user_id: str):
    """Detect health anomalies"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        
        user_data = users_db[user_id]
        anomalies = {}
        
        # Detect anomalies for key metrics
        if "heart_rate_history" in user_data:
            anomalies["heart_rate"] = anomaly_detector.detect_anomalies(
                "heart_rate",
                user_data["heart_rate_history"],
                [datetime.now() - timedelta(days=i) for i in range(len(user_data["heart_rate_history"]))]
            )
        
        return {
            "user_id": user_id,
            "anomalies": anomalies,
            "detection_timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error detecting anomalies: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ====================== WEARABLE API ENDPOINTS ======================

@app.post("/api/v1/wearable/fitbit/connect")
async def connect_fitbit(user_id: str, auth_code: str):
    """Connect Fitbit account"""
    try:
        success = fitbit_api.authenticate(auth_code)

        if success:
            if user_id not in users_db:
                users_db[user_id] = {}

            users_db[user_id]["fitbit_connected"] = True
            return {"status": "fitbit_connected", "user_id": fitbit_api.user_id}
        else:
            raise HTTPException(status_code=400, detail="Fitbit authentication failed")
    except Exception as e:
        logger.error(f"Error connecting Fitbit: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/wearable/apple-health/connect")
async def connect_apple_health(user_id: str):
    """Initialize Apple Health connection"""
    try:
        if user_id not in users_db:
            users_db[user_id] = {}
        users_db[user_id]["apple_health_connected"] = True

        return {
            "status": "apple_health_ready",
            "message": "Apple Health integration ready",
            "permissions_needed": [
                "HKQuantityTypeIdentifierStepCount",
                "HKQuantityTypeIdentifierHeartRate",
                "HKCategoryTypeIdentifierSleepAnalysis"
            ]
        }
    except Exception as e:
        logger.error(f"Error connecting Apple Health: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ====================== DOCTOR VISIT PREPARATION ======================

@app.get("/api/v1/doctor/visit-prep")
async def prepare_doctor_visit(user_id: str):
    """Prepare comprehensive health summary for doctor visit"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        user_data = users_db[user_id]

        return {
            "visit_preparation": {
                "date": datetime.now().strftime("%Y-%m-%d"),
                "user_id": user_id,
                "key_metrics": {
                    "average_steps": user_data.get("avg_steps", 0),
                    "average_heart_rate": user_data.get("avg_hr", 0),
                    "average_sleep_hours": user_data.get("avg_sleep", 0),
                    "weight_trend": "stable",
                    "blood_pressure_trend": "normal"
                },
                "health_concerns": [
                    "High stress levels in evening",
                    "Irregular sleep pattern",
                    "Low daily water intake"
                ],
                "questions_to_ask": [
                    "Are my sleep irregularities concerning?",
                    "What stress management techniques do you recommend?"
                ],
                "recent_anomalies": user_data.get("anomalies", []),
                "goal_progress": user_data.get("goals", {})
            }
        }
    except Exception as e:
        logger.error(f"Error preparing doctor visit: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ====================== USER MANAGEMENT ENDPOINTS ======================

@app.post("/api/v1/user/register")
async def register_user(user_profile: Dict):
    """Register a new user"""
    try:
        user_id = f"user_{datetime.now().timestamp()}"
        users_db[user_id] = {
            "profile": user_profile,
            "created_at": datetime.now().isoformat(),
            "goals": {},
            "meals": [],
            "sleep_logs": [],
            "health_history": []
        }
        return {"status": "user_registered", "user_id": user_id}
    except Exception as e:
        logger.error(f"Error registering user: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/user/{user_id}/profile")
async def get_user_profile(user_id: str):
    """Get user profile"""
    try:
        if user_id not in users_db:
            raise HTTPException(status_code=404, detail="User not found")
        return users_db[user_id]
    except Exception as e:
        logger.error(f"Error getting user profile: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ====================== ERROR HANDLERS ======================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )

if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )