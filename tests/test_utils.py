"""Test suite for utilities"""
import unittest
import numpy as np
from datetime import datetime, timedelta
from src.utils.scaledown_compression import HealthDataCompressor
from src.utils.anomaly_detection import AnomalyDetector
from src.utils.goal_framework import GoalFramework, GoalType

class TestHealthDataCompressor(unittest.TestCase):
    """Test cases for HealthDataCompressor"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.compressor = HealthDataCompressor(target_compression_ratio=0.2)
        self.sample_data = [
            {
                "steps": 8000 + i * 100,
                "calories_burned": 2000 + i * 50,
                "heart_rate": 70 + i * 2,
                "sleep_minutes": 480 + i * 10,
                "active_minutes": 60 + i * 5,
                "distance_km": 8 + i * 0.5
            }
            for i in range(100)
        ]
    
    def test_compression(self):
        """Test data compression"""
        compressed, metadata = self.compressor.compress_health_history(self.sample_data)
        
        self.assertLess(len(compressed), len(self.sample_data))
        self.assertIn("compression_ratio", metadata)
        self.assertGreater(metadata["space_saved_percent"], 50)
    
    def test_empty_data(self):
        """Test compression with empty data"""
        compressed, metadata = self.compressor.compress_health_history([])
        
        self.assertEqual(len(compressed), 0)

class TestAnomalyDetector(unittest.TestCase):
    """Test cases for AnomalyDetector"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.detector = AnomalyDetector(threshold=2.5)
        self.normal_values = [70, 72, 71, 69, 72, 70, 71]
        self.timestamps = [datetime.now() - timedelta(days=i) for i in range(7)]
    
    def test_anomaly_detection(self):
        """Test anomaly detection"""
        anomalies = self.detector.detect_anomalies(
            "heart_rate",
            self.normal_values,
            self.timestamps
        )
        
        # Normal values should have few/no anomalies
        self.assertLessEqual(len(anomalies), 1)
    
    def test_anomaly_with_outliers(self):
        """Test anomaly detection with outliers"""
        values_with_outliers = [70, 72, 71, 69, 150, 70, 71]  # 150 is outlier
        
        anomalies = self.detector.detect_anomalies(
            "heart_rate",
            values_with_outliers,
            self.timestamps
        )
        
        self.assertGreater(len(anomalies), 0)

class TestGoalFramework(unittest.TestCase):
    """Test cases for GoalFramework"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.framework = GoalFramework()
    
    def test_create_goal(self):
        """Test goal creation"""
        goal = self.framework.create_goal(
            goal_type=GoalType.STEPS,
            title="Daily Steps",
            description="Walk 10,000 steps daily",
            target_value=10000
        )
        
        self.assertIsNotNone(goal.goal_id)
        self.assertEqual(goal.target_value, 10000)
    
    def test_update_goal_progress(self):
        """Test goal progress update"""
        goal = self.framework.create_goal(
            goal_type=GoalType.STEPS,
            title="Daily Steps",
            description="Walk 10,000 steps daily",
            target_value=10000
        )
        
        updated_goal = self.framework.update_goal_progress(goal.goal_id, 7000)
        
        self.assertEqual(updated_goal.current_value, 7000)
        self.assertEqual(updated_goal.get_progress_percentage(), 70)
    
    def test_goal_completion(self):
        """Test goal completion"""
        goal = self.framework.create_goal(
            goal_type=GoalType.STEPS,
            title="Daily Steps",
            description="Walk 10,000 steps daily",
            target_value=10000
        )
        
        updated_goal = self.framework.update_goal_progress(goal.goal_id, 10000)
        
        self.assertTrue(updated_goal.is_achieved())

if __name__ == "__main__":
    unittest.main()
