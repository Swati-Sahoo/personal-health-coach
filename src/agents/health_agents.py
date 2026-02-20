"""AI-powered health agents for personalized recommendations"""
import logging
from datetime import datetime
from typing import Dict, List, Optional
from abc import ABC, abstractmethod
import json
import google.generativeai as genai
from src.models.health_models import Recommendation, NutritionData, ExerciseData, SleepData
from config import GEMINI_API_KEY

# Configure Gemini API
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

logger = logging.getLogger(__name__)

class HealthAgent(ABC):
    """Base class for health recommendation agents"""
    
    def __init__(self, user_profile: Dict, historical_data: Dict):
        self.user_profile = user_profile
        self.historical_data = historical_data
        self.model = genai.GenerativeModel('gemini-pro')  # Using Gemini Pro
    
    @abstractmethod
    def generate_recommendations(self) -> List[Recommendation]:
        """Generate personalized recommendations based on user data"""
        pass
    
    @abstractmethod
    def analyze_trends(self) -> Dict:
        """Analyze health trends"""
        pass

class NutritionAgent(HealthAgent):
    """Nutrition tracking and meal planning agent"""
    
    def generate_recommendations(self) -> List[Recommendation]:
        """Generate nutrition recommendations"""
        recommendations = []
        
        try:
            # Analyze current nutrition patterns
            nutrition_data = self.historical_data.get("nutrition", [])
            
            if not nutrition_data:
                return []
            
            # Calculate average macros
            avg_calories = sum(d.get("calories", 0) for d in nutrition_data) / len(nutrition_data)
            avg_protein = sum(d.get("protein", 0) for d in nutrition_data) / len(nutrition_data)
            avg_carbs = sum(d.get("carbs", 0) for d in nutrition_data) / len(nutrition_data)
            avg_fat = sum(d.get("fat", 0) for d in nutrition_data) / len(nutrition_data)
            
            # Recommendation 1: Calorie balance
            if avg_calories < 1800:
                recommendations.append(Recommendation(
                    recommendation_id="nutri_001",
                    category="nutrition",
                    title="Increase Calorie Intake",
                    description="Your average daily calories are below recommended levels. Consider adding nutrient-dense snacks.",
                    priority="high",
                    implementation_steps=[
                        "Add protein-rich snacks (nuts, yogurt)",
                        "Include more whole grains and healthy fats",
                        "Track meals consistently for 2 weeks"
                    ],
                    expected_benefits=[
                        "More sustained energy levels",
                        "Better muscle recovery",
                        "Improved workout performance"
                    ],
                    confidence_score=0.85
                ))
            elif avg_calories > 2500:
                recommendations.append(Recommendation(
                    recommendation_id="nutri_002",
                    category="nutrition",
                    title="Moderate Calorie Intake",
                    description="Your average daily calories are higher than recommended. Review portion sizes.",
                    priority="medium",
                    implementation_steps=[
                        "Use smaller plates",
                        "Drink water before meals",
                        "Reduce processed foods"
                    ],
                    expected_benefits=[
                        "Improved energy management",
                        "Better weight control",
                        "Reduced fatigue"
                    ],
                    confidence_score=0.80
                ))
            
            # Recommendation 2: Protein intake
            if avg_protein < 50:
                recommendations.append(Recommendation(
                    recommendation_id="nutri_003",
                    category="nutrition",
                    title="Increase Protein Intake",
                    description="Your protein intake is low. Increase to support muscle repair and recovery.",
                    priority="high",
                    implementation_steps=[
                        "Add lean meat, fish, or tofu to each meal",
                        "Include Greek yogurt and eggs in breakfast",
                        "Aim for 1.6g per kg body weight"
                    ],
                    expected_benefits=[
                        "Better muscle recovery",
                        "Improved satiety",
                        "Enhanced strength training results"
                    ],
                    confidence_score=0.90
                ))
            
            # Recommendation 3: Hydration (estimated from water intake)
            water_intake = sum(d.get("water", 0) for d in nutrition_data) / len(nutrition_data)
            if water_intake < 6:  # Less than 6 liters
                recommendations.append(Recommendation(
                    recommendation_id="hydri_001",
                    category="nutrition",
                    title="Increase Daily Water Intake",
                    description="Staying hydrated improves energy, cognitive function, and athletic performance.",
                    priority="medium",
                    implementation_steps=[
                        "Drink a glass of water with each meal",
                        "Keep a water bottle during workouts",
                        "Set reminders to drink every hour"
                    ],
                    expected_benefits=[
                        "Improved energy levels",
                        "Better cognitive function",
                        "Enhanced exercise performance",
                        "Clearer skin"
                    ],
                    confidence_score=0.85
                ))
            
        except Exception as e:
            logger.error(f"Error generating nutrition recommendations: {e}")
        
        return recommendations
    
    def analyze_trends(self) -> Dict:
        """Analyze nutrition trends"""
        nutrition_data = self.historical_data.get("nutrition", [])
        
        if not nutrition_data:
            return {"status": "insufficient_data"}
        
        return {
            "avg_daily_calories": sum(d.get("calories", 0) for d in nutrition_data) / len(nutrition_data),
            "avg_protein_g": sum(d.get("protein", 0) for d in nutrition_data) / len(nutrition_data),
            "avg_carbs_g": sum(d.get("carbs", 0) for d in nutrition_data) / len(nutrition_data),
            "avg_fat_g": sum(d.get("fat", 0) for d in nutrition_data) / len(nutrition_data),
            "total_days_tracked": len(nutrition_data),
            "meal_consistency": "high" if len(nutrition_data) > 20 else "medium" if len(nutrition_data) > 10 else "low"
        }

class ExerciseAgent(HealthAgent):
    """Exercise planning and activity tracking agent"""
    
    def generate_recommendations(self) -> List[Recommendation]:
        """Generate exercise recommendations"""
        recommendations = []
        
        try:
            exercise_data = self.historical_data.get("exercise", [])
            
            if not exercise_data:
                recommendations.append(Recommendation(
                    recommendation_id="exer_001",
                    category="exercise",
                    title="Start Regular Exercise Routine",
                    description="Begin with 150 minutes of moderate-intensity exercise per week.",
                    priority="high",
                    implementation_steps=[
                        "Choose enjoyable activities (walking, swimming, cycling)",
                        "Start with 30 minutes, 3 days per week",
                        "Gradually increase to 5 days per week",
                        "Add strength training 2 days per week"
                    ],
                    expected_benefits=[
                        "Improved cardiovascular health",
                        "Better weight management",
                        "Enhanced mood and mental health",
                        "Increased energy"
                    ],
                    confidence_score=0.95
                ))
                return recommendations
            
            # Calculate average weekly activity
            total_minutes = sum(e.get("duration_minutes", 0) for e in exercise_data)
            weeks = max(1, len(exercise_data) // 7)
            weekly_avg = total_minutes / weeks if weeks > 0 else 0
            
            # Recommendation 1: Weekly exercise targets
            if weekly_avg < 150:
                recommendations.append(Recommendation(
                    recommendation_id="exer_002",
                    category="exercise",
                    title="Increase Weekly Exercise Duration",
                    description=f"Current: {weekly_avg:.0f} min/week. Target: 150 min/week for health benefits.",
                    priority="high",
                    implementation_steps=[
                        "Add one 30-minute session per week",
                        "Mix cardio and strength training",
                        "Start small and build consistency"
                    ],
                    expected_benefits=[
                        "Reduced risk of chronic diseases",
                        "Better cardiovascular fitness",
                        "Improved mental health"
                    ],
                    confidence_score=0.88
                ))
            
            # Recommendation 2: Workout variety
            activity_types = set(e.get("activity", "") for e in exercise_data)
            if len(activity_types) < 3:
                recommendations.append(Recommendation(
                    recommendation_id="exer_003",
                    category="exercise",
                    title="Add Workout Variety",
                    description="Diversify your workouts to target different fitness areas.",
                    priority="medium",
                    implementation_steps=[
                        "Combine cardio (running, cycling) with strength training",
                        "Add flexibility work (yoga, stretching)",
                        "Include high-intensity interval training (HIIT)",
                        "Do this 2-3 times per week"
                    ],
                    expected_benefits=[
                        "Balanced fitness development",
                        "Reduced injury risk",
                        "Better adherence and enjoyment"
                    ],
                    confidence_score=0.85
                ))
            
        except Exception as e:
            logger.error(f"Error generating exercise recommendations: {e}")
        
        return recommendations
    
    def analyze_trends(self) -> Dict:
        """Analyze exercise trends"""
        exercise_data = self.historical_data.get("exercise", [])
        
        if not exercise_data:
            return {"status": "no_exercise_data"}
        
        return {
            "total_minutes": sum(e.get("duration_minutes", 0) for e in exercise_data),
            "avg_daily_minutes": sum(e.get("duration_minutes", 0) for e in exercise_data) / len(exercise_data),
            "activity_types": list(set(e.get("activity", "unknown") for e in exercise_data)),
            "avg_calories_burned": sum(e.get("calories_burned", 0) for e in exercise_data) / len(exercise_data),
            "total_workouts": len(exercise_data),
            "most_common_activity": max(set(e.get("activity", "") for e in exercise_data), 
                                       key=lambda x: sum(1 for e in exercise_data if e.get("activity") == x))
        }

class SleepAgent(HealthAgent):
    """Sleep analysis and optimization agent"""
    
    def generate_recommendations(self) -> List[Recommendation]:
        """Generate sleep recommendations"""
        recommendations = []
        
        try:
            sleep_data = self.historical_data.get("sleep", [])
            
            if not sleep_data:
                recommendations.append(Recommendation(
                    recommendation_id="sleep_001",
                    category="sleep",
                    title="Start Tracking Sleep",
                    description="Begin tracking sleep to improve health and recovery.",
                    priority="medium",
                    implementation_steps=[
                        "Use a fitness tracker or sleep app",
                        "Track bedtime and wake time daily",
                        "Note sleep quality and disturbances",
                        "Aim for 7-9 hours nightly"
                    ],
                    expected_benefits=[
                        "Better energy levels",
                        "Enhanced mental clarity",
                        "Improved recovery",
                        "Better immune function"
                    ],
                    confidence_score=0.90
                ))
                return recommendations
            
            # Calculate average sleep
            avg_sleep = sum(s.get("total_minutes", 0) for s in sleep_data) / len(sleep_data) / 60
            avg_quality = sum(s.get("quality_score", 0) for s in sleep_data) / len(sleep_data)
            
            # Recommendation 1: Sleep duration
            if avg_sleep < 7:
                recommendations.append(Recommendation(
                    recommendation_id="sleep_002",
                    category="sleep",
                    title="Increase Sleep Duration",
                    description=f"Current average: {avg_sleep:.1f}h/night. Target: 7-9 hours for optimal health.",
                    priority="high",
                    implementation_steps=[
                        "Set a consistent bedtime 30 min earlier",
                        "Create a relaxing pre-sleep routine",
                        "Avoid screens 1 hour before bed",
                        "Keep bedroom cool and dark"
                    ],
                    expected_benefits=[
                        "Better daytime energy",
                        "Improved focus and memory",
                        "Faster workout recovery",
                        "Better mood and emotional regulation"
                    ],
                    confidence_score=0.92
                ))
            elif avg_sleep > 10:
                recommendations.append(Recommendation(
                    recommendation_id="sleep_003",
                    category="sleep",
                    title="Optimize Sleep Duration",
                    description=f"You're sleeping {avg_sleep:.1f}h/night. Consider if you feel well-rested.",
                    priority="low",
                    implementation_steps=[
                        "Gradually shift bedtime 15-30 min later",
                        "Increase daytime activity level",
                        "Expose yourself to morning light"
                    ],
                    expected_benefits=[
                        "More time for daily activities",
                        "Maintained health benefits",
                        "Better sleep efficiency"
                    ],
                    confidence_score=0.75
                ))
            
            # Recommendation 2: Sleep quality
            if avg_quality < 70:
                recommendations.append(Recommendation(
                    recommendation_id="sleep_004",
                    category="sleep",
                    title="Improve Sleep Quality",
                    description="Your sleep quality score is below optimal. Improve sleep conditions.",
                    priority="high",
                    implementation_steps=[
                        "Exercise regularly but not close to bedtime",
                        "Limit caffeine after 2 PM",
                        "Try meditation or deep breathing before bed",
                        "Maintain consistent sleep schedule"
                    ],
                    expected_benefits=[
                        "Feel more rested",
                        "Faster recovery",
                        "Better daytime performance",
                        "Improved mood"
                    ],
                    confidence_score=0.87
                ))
            
        except Exception as e:
            logger.error(f"Error generating sleep recommendations: {e}")
        
        return recommendations
    
    def analyze_trends(self) -> Dict:
        """Analyze sleep trends"""
        sleep_data = self.historical_data.get("sleep", [])
        
        if not sleep_data:
            return {"status": "no_sleep_data"}
        
        return {
            "avg_total_hours": sum(s.get("total_minutes", 0) for s in sleep_data) / len(sleep_data) / 60,
            "avg_deep_sleep_percent": sum(s.get("deep_sleep", 0) for s in sleep_data) / sum(s.get("total_minutes", 0) for s in sleep_data) * 100 if sleep_data else 0,
            "avg_quality_score": sum(s.get("quality_score", 0) for s in sleep_data) / len(sleep_data),
            "total_nights_tracked": len(sleep_data),
            "consistency": "high" if len(sleep_data) > 20 else "medium" if len(sleep_data) > 10 else "low"
        }

class AICoachOrchestrator:
    """Coordinates multiple health agents"""
    
    def __init__(self, user_profile: Dict, historical_data: Dict):
        self.nutrition_agent = NutritionAgent(user_profile, historical_data)
        self.exercise_agent = ExerciseAgent(user_profile, historical_data)
        self.sleep_agent = SleepAgent(user_profile, historical_data)
        self.agents = {
            "nutrition": self.nutrition_agent,
            "exercise": self.exercise_agent,
            "sleep": self.sleep_agent
        }
    
    def generate_comprehensive_plan(self) -> Dict:
        """Generate comprehensive health plan from all agents"""
        plan = {
            "generated_at": datetime.now().isoformat(),
            "agents": {}
        }
        
        for agent_name, agent in self.agents.items():
            plan["agents"][agent_name] = {
                "recommendations": [r.to_dict() for r in agent.generate_recommendations()],
                "trends": agent.analyze_trends()
            }
        
        return plan
