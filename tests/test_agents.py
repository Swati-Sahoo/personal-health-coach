"""Test suite for health agents"""
import unittest
from datetime import datetime
from src.agents.health_agents import (
    NutritionAgent, ExerciseAgent, SleepAgent
)
from src.models.health_models import Recommendation

class TestNutritionAgent(unittest.TestCase):
    """Test cases for Nutrition Agent"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.user_profile = {
            "age": 30,
            "weight_kg": 70,
            "height_cm": 175,
            "activity_level": "moderate"
        }
        self.historical_data = {
            "nutrition": [
                {"calories": 1800, "protein": 80, "carbs": 200, "fat": 60},
                {"calories": 1900, "protein": 85, "carbs": 210, "fat": 65},
                {"calories": 1700, "protein": 75, "carbs": 190, "fat": 55}
            ]
        }
    
    def test_generate_recommendations(self):
        """Test nutrition recommendations generation"""
        agent = NutritionAgent(self.user_profile, self.historical_data)
        recs = agent.generate_recommendations()
        
        self.assertIsInstance(recs, list)
        for rec in recs:
            self.assertIsInstance(rec, Recommendation)
    
    def test_analyze_trends(self):
        """Test nutrition trend analysis"""
        agent = NutritionAgent(self.user_profile, self.historical_data)
        trends = agent.analyze_trends()
        
        self.assertIsInstance(trends, dict)
        self.assertIn("calorie_trend", trends)

class TestExerciseAgent(unittest.TestCase):
    """Test cases for Exercise Agent"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.user_profile = {
            "age": 30,
            "fitness_level": "intermediate",
            "goal": "build_muscle"
        }
        self.historical_data = {
            "exercise": [
                {"type": "running", "duration": 30, "distance": 5},
                {"type": "gym", "duration": 45, "exercises": ["bench press", "squats"]}
            ]
        }
    
    def test_generate_recommendations(self):
        """Test exercise recommendations"""
        agent = ExerciseAgent(self.user_profile, self.historical_data)
        recs = agent.generate_recommendations()
        
        self.assertIsInstance(recs, list)

class TestSleepAgent(unittest.TestCase):
    """Test cases for Sleep Agent"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.user_profile = {
            "age": 30,
            "wake_time": "07:00"
        }
        self.historical_data = {
            "sleep": [
                {"start": "23:00", "end": "07:00", "quality": 7},
                {"start": "23:30", "end": "07:30", "quality": 6}
            ]
        }
    
    def test_generate_recommendations(self):
        """Test sleep recommendations"""
        agent = SleepAgent(self.user_profile, self.historical_data)
        recs = agent.generate_recommendations()
        
        self.assertIsInstance(recs, list)

if __name__ == "__main__":
    unittest.main()
