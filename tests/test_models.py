"""Test suite for health models"""
import unittest
from datetime import datetime
from src.models.health_models import (
    HealthMetrics, SleepData, NutritionData,
    ActivityType, MealType
)

class TestHealthMetrics(unittest.TestCase):
    """Test cases for HealthMetrics"""
    
    def test_creation(self):
        """Test HealthMetrics creation"""
        metrics = HealthMetrics(
            timestamp=datetime.now(),
            steps=10000,
            heart_rate=72,
            calories_burned=500
        )
        
        self.assertEqual(metrics.steps, 10000)
        self.assertEqual(metrics.heart_rate, 72)
        self.assertEqual(metrics.calories_burned, 500)
    
    def test_to_dict(self):
        """Test conversion to dictionary"""
        metrics = HealthMetrics(
            timestamp=datetime.now(),
            steps=10000
        )
        
        result = metrics.to_dict()
        self.assertIsInstance(result, dict)
        self.assertEqual(result['steps'], 10000)

class TestSleepData(unittest.TestCase):
    """Test cases for SleepData"""
    
    def test_creation(self):
        """Test SleepData creation"""
        now = datetime.now()
        sleep = SleepData(
            timestamp=now,
            start_time=now,
            end_time=now,
            total_minutes=480,
            deep_sleep_minutes=120,
            light_sleep_minutes=300,
            rem_sleep_minutes=60,
            awake_minutes=0
        )
        
        self.assertEqual(sleep.total_minutes, 480)
        self.assertEqual(sleep.deep_sleep_minutes, 120)

class TestNutritionData(unittest.TestCase):
    """Test cases for NutritionData"""
    
    def test_creation(self):
        """Test NutritionData creation"""
        nutrition = NutritionData(
            timestamp=datetime.now(),
            meal_type=MealType.BREAKFAST,
            food_items=["eggs", "toast"],
            calories=400,
            protein_g=20
        )
        
        self.assertEqual(nutrition.calories, 400)
        self.assertEqual(nutrition.protein_g, 20)
        self.assertEqual(len(nutrition.food_items), 2)

if __name__ == "__main__":
    unittest.main()
