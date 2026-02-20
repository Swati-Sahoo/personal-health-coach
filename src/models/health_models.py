"""Data models for health monitoring system"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Union
from enum import Enum

class ActivityType(Enum):
    """Types of physical activities"""
    WALKING = "walking"
    RUNNING = "running"
    CYCLING = "cycling"
    SWIMMING = "swimming"
    YOGA = "yoga"
    GYM = "gym"
    SPORTS = "sports"
    OTHER = "other"

class MealType(Enum):
    """Types of meals"""
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"

@dataclass
class HealthMetrics:
    """Core health metrics"""
    timestamp: datetime
    steps: int = 0
    heart_rate: int = 0
    calories_burned: float = 0.0
    distance_km: float = 0.0
    active_minutes: int = 0
    resting_heart_rate: int = 0
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            'timestamp': self.timestamp.isoformat(),
            'steps': self.steps,
            'heart_rate': self.heart_rate,
            'calories_burned': self.calories_burned,
            'distance_km': self.distance_km,
            'active_minutes': self.active_minutes,
            'resting_heart_rate': self.resting_heart_rate,
        }

@dataclass
class SleepData:
    """Sleep tracking data"""
    timestamp: datetime
    start_time: datetime
    end_time: datetime
    total_minutes: int
    deep_sleep_minutes: int
    light_sleep_minutes: int
    rem_sleep_minutes: int
    awake_minutes: int
    sleep_quality_score: float = 0.0
    
    def to_dict(self) -> Dict:
        return {
            'timestamp': self.timestamp.isoformat(),
            'start_time': self.start_time.isoformat(),
            'end_time': self.end_time.isoformat(),
            'total_minutes': self.total_minutes,
            'deep_sleep': self.deep_sleep_minutes,
            'light_sleep': self.light_sleep_minutes,
            'rem_sleep': self.rem_sleep_minutes,
            'awake_minutes': self.awake_minutes,
            'quality_score': self.sleep_quality_score,
        }

@dataclass
class NutritionData:
    """Nutrition tracking data"""
    timestamp: datetime
    meal_type: MealType
    food_items: List[str] = field(default_factory=list)
    calories: float = 0.0
    protein_g: float = 0.0
    carbs_g: float = 0.0
    fat_g: float = 0.0
    fiber_g: float = 0.0
    sodium_mg: float = 0.0
    water_ml: float = 0.0
    
    def to_dict(self) -> Dict:
        return {
            'timestamp': self.timestamp.isoformat(),
            'meal_type': self.meal_type.value,
            'food_items': self.food_items,
            'calories': self.calories,
            'protein': self.protein_g,
            'carbs': self.carbs_g,
            'fat': self.fat_g,
            'fiber': self.fiber_g,
            'sodium': self.sodium_mg,
            'water': self.water_ml,
        }

@dataclass
class ExerciseData:
    """Exercise and workout data"""
    timestamp: datetime
    activity_type: ActivityType
    duration_minutes: int
    calories_burned: float
    distance_km: float = 0.0
    intensity: str = "moderate"  # light, moderate, high, very_high
    heart_rate_avg: int = 0
    heart_rate_max: int = 0
    
    def to_dict(self) -> Dict:
        return {
            'timestamp': self.timestamp.isoformat(),
            'activity': self.activity_type.value,
            'duration': self.duration_minutes,
            'calories': self.calories_burned,
            'distance': self.distance_km,
            'intensity': self.intensity,
            'hr_avg': self.heart_rate_avg,
            'hr_max': self.heart_rate_max,
        }

@dataclass
class HealthGoal:
    """User health goals"""
    goal_id: str
    goal_type: str  # steps, calories, sleep, weight, etc.
    target_value: float
    current_value: float = 0.0
    unit: str = ""
    start_date: datetime = field(default_factory=datetime.now)
    target_date: datetime = field(default_factory=datetime.now)
    priority: str = "medium"  # low, medium, high
    progress_percentage: float = 0.0
    
    def to_dict(self) -> Dict:
        return {
            'goal_id': self.goal_id,
            'goal_type': self.goal_type,
            'target': self.target_value,
            'current': self.current_value,
            'unit': self.unit,
            'start_date': self.start_date.isoformat(),
            'target_date': self.target_date.isoformat(),
            'priority': self.priority,
            'progress': self.progress_percentage,
        }

@dataclass
class Recommendation:
    """AI-powered recommendation"""
    recommendation_id: str
    category: str  # nutrition, exercise, sleep, etc.
    title: str
    description: str
    priority: str = "medium"  # low, medium, high
    implementation_steps: List[str] = field(default_factory=list)
    expected_benefits: List[str] = field(default_factory=list)
    confidence_score: float = 0.0
    created_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict:
        return {
            'id': self.recommendation_id,
            'category': self.category,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'steps': self.implementation_steps,
            'benefits': self.expected_benefits,
            'confidence': self.confidence_score,
            'created_at': self.created_at.isoformat(),
        }

@dataclass
class AnomalyAlert:
    """Anomaly detection alert"""
    alert_id: str
    metric_name: str
    detected_value: float
    expected_range: tuple  # (min, max)
    severity: str = "moderate"  # low, moderate, high, critical
    description: str = ""
    recommended_action: str = ""
    detected_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict:
        return {
            'alert_id': self.alert_id,
            'metric': self.metric_name,
            'value': self.detected_value,
            'expected_min': self.expected_range[0],
            'expected_max': self.expected_range[1],
            'severity': self.severity,
            'description': self.description,
            'action': self.recommended_action,
            'detected_at': self.detected_at.isoformat(),
        }

@dataclass
class UserProfile:
    """User profile and personal information"""
    user_id: str
    name: str
    age: int
    gender: str  # M, F, Other
    height_cm: float
    weight_kg: float
    activity_level: str = "moderate"  # sedentary, light, moderate, active, very_active
    health_conditions: List[str] = field(default_factory=list)
    medications: List[str] = field(default_factory=list)
    allergies: List[str] = field(default_factory=list)
    fitness_goals: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict:
        return {
            'user_id': self.user_id,
            'name': self.name,
            'age': self.age,
            'gender': self.gender,
            'height': self.height_cm,
            'weight': self.weight_kg,
            'activity_level': self.activity_level,
            'conditions': self.health_conditions,
            'medications': self.medications,
            'allergies': self.allergies,
            'fitness_goals': self.fitness_goals,
            'created_at': self.created_at.isoformat(),
        }
