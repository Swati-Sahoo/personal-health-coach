"""Health Goal Setting and Tracking Framework"""
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

class GoalType(Enum):
    """Types of health goals"""
    WEIGHT = "weight"
    STEPS = "steps"
    CALORIES = "calories"
    SLEEP = "sleep"
    WATER = "water"
    EXERCISE_MINUTES = "exercise_minutes"
    HEART_RATE = "heart_rate"
    MEDITATION = "meditation"
    NUTRITION_BALANCE = "nutrition_balance"

class GoalStatus(Enum):
    """Status of health goals"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    ON_TRACK = "on_track"
    AT_RISK = "at_risk"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class HealthGoal:
    """Represents a health goal"""
    goal_id: str
    goal_type: GoalType
    title: str
    description: str
    target_value: float
    current_value: float = 0.0
    unit: str = ""
    start_date: datetime = field(default_factory=datetime.now)
    end_date: Optional[datetime] = None
    status: GoalStatus = GoalStatus.NOT_STARTED
    priority: str = "medium"  # low, medium, high
    tags: List[str] = field(default_factory=list)
    
    def get_progress_percentage(self) -> float:
        """Calculate progress percentage"""
        if self.target_value == 0:
            return 0.0
        progress = (self.current_value / self.target_value) * 100
        return min(progress, 100)
    
    def is_achieved(self) -> bool:
        """Check if goal is achieved"""
        return self.current_value >= self.target_value
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            'goal_id': self.goal_id,
            'goal_type': self.goal_type.value,
            'title': self.title,
            'description': self.description,
            'target': self.target_value,
            'current': self.current_value,
            'unit': self.unit,
            'progress_percent': self.get_progress_percentage(),
            'status': self.status.value,
            'priority': self.priority,
            'tags': self.tags
        }

class GoalFramework:
    """Framework for setting and tracking health goals"""
    
    def __init__(self):
        """Initialize goal framework"""
        self.goals: Dict[str, HealthGoal] = {}
        self.goal_history: List[Dict] = []
    
    def create_goal(self,
                   goal_type: GoalType,
                   title: str,
                   description: str,
                   target_value: float,
                   end_date: Optional[datetime] = None,
                   priority: str = "medium",
                   tags: List[str] = None) -> HealthGoal:
        """
        Create a new health goal
        
        Args:
            goal_type: Type of goal
            title: Goal title
            description: Goal description
            target_value: Target value to achieve
            end_date: When goal should be completed
            priority: Priority level
            tags: Tags for categorization
            
        Returns:
            Created HealthGoal object
        """
        goal_id = f"goal_{datetime.now().timestamp()}"
        
        if end_date is None:
            end_date = datetime.now() + timedelta(days=30)
        
        goal = HealthGoal(
            goal_id=goal_id,
            goal_type=goal_type,
            title=title,
            description=description,
            target_value=target_value,
            end_date=end_date,
            priority=priority,
            tags=tags or [],
            status=GoalStatus.NOT_STARTED
        )
        
        self.goals[goal_id] = goal
        logger.info(f"Created goal: {title}")
        return goal
    
    def update_goal_progress(self, goal_id: str, current_value: float) -> HealthGoal:
        """
        Update progress on a goal
        
        Args:
            goal_id: ID of the goal
            current_value: Current value achieved
            
        Returns:
            Updated HealthGoal
        """
        if goal_id not in self.goals:
            raise ValueError(f"Goal not found: {goal_id}")
        
        goal = self.goals[goal_id]
        goal.current_value = current_value
        
        # Update status
        if goal.is_achieved():
            goal.status = GoalStatus.COMPLETED
        else:
            progress = goal.get_progress_percentage()
            days_remaining = (goal.end_date - datetime.now()).days if goal.end_date else 30
            
            if days_remaining <= 0:
                goal.status = GoalStatus.FAILED
            elif progress >= 70:
                goal.status = GoalStatus.ON_TRACK
            elif progress >= 40:
                goal.status = GoalStatus.IN_PROGRESS
            else:
                goal.status = GoalStatus.AT_RISK
        
        logger.info(f"Updated goal {goal_id}: {progress:.1f}% complete")
        return goal
    
    def get_all_goals(self, status_filter: Optional[GoalStatus] = None) -> List[HealthGoal]:
        """
        Get all goals, optionally filtered by status
        
        Args:
            status_filter: Optional status to filter by
            
        Returns:
            List of HealthGoal objects
        """
        goals = list(self.goals.values())
        
        if status_filter:
            goals = [g for g in goals if g.status == status_filter]
        
        return sorted(goals, key=lambda g: g.priority == "high", reverse=True)
    
    def get_goal_recommendations(self, goals: List[HealthGoal]) -> List[Dict]:
        """
        Generate recommendations based on goal progress
        
        Args:
            goals: List of health goals to analyze
            
        Returns:
            List of recommendation dictionaries
        """
        recommendations = []
        
        for goal in goals:
            if goal.status == GoalStatus.AT_RISK:
                recommendations.append({
                    "goal_id": goal.goal_id,
                    "type": "at_risk",
                    "message": f"{goal.title} is at risk. Current: {goal.current_value} / {goal.target_value}",
                    "priority": "high",
                    "actions": self._get_recovery_actions(goal)
                })
            elif goal.status == GoalStatus.ON_TRACK:
                recommendations.append({
                    "goal_id": goal.goal_id,
                    "type": "on_track",
                    "message": f"{goal.title} is on track! Keep up the good work.",
                    "priority": "low",
                    "actions": ["Continue current routine", "Celebrate small wins"]
                })
        
        return recommendations
    
    def _get_recovery_actions(self, goal: HealthGoal) -> List[str]:
        """Generate recovery actions for at-risk goals"""
        actions = []
        
        if goal.goal_type == GoalType.STEPS:
            actions = ["Increase daily walks", "Use stairs instead of elevator", "Park car farther away"]
        elif goal.goal_type == GoalType.WATER:
            actions = ["Set water intake reminders", "Drink water with each meal", "Carry water bottle"]
        elif goal.goal_type == GoalType.SLEEP:
            actions = ["Establish regular bedtime", "Reduce screen time before bed", "Create dark sleep environment"]
        elif goal.goal_type == GoalType.EXERCISE_MINUTES:
            actions = ["Schedule exercise time", "Start with shorter sessions", "Find an accountability partner"]
        else:
            actions = ["Review goal progress", "Adjust approach if needed", "Consult health professional"]
        
        return actions
    
    def get_goal_dashboard_summary(self) -> Dict:
        """
        Get summary of all goals for dashboard
        
        Returns:
            Dictionary with goal statistics
        """
        all_goals = self.get_all_goals()
        
        if not all_goals:
            return {
                "total_goals": 0,
                "completed": 0,
                "on_track": 0,
                "at_risk": 0,
                "not_started": 0
            }
        
        return {
            "total_goals": len(all_goals),
            "completed": len([g for g in all_goals if g.status == GoalStatus.COMPLETED]),
            "on_track": len([g for g in all_goals if g.status == GoalStatus.ON_TRACK]),
            "at_risk": len([g for g in all_goals if g.status == GoalStatus.AT_RISK]),
            "in_progress": len([g for g in all_goals if g.status == GoalStatus.IN_PROGRESS]),
            "not_started": len([g for g in all_goals if g.status == GoalStatus.NOT_STARTED]),
            "average_progress": sum(g.get_progress_percentage() for g in all_goals) / len(all_goals),
            "goals_by_type": self._summarize_by_type(all_goals)
        }
    
    def _summarize_by_type(self, goals: List[HealthGoal]) -> Dict[str, List[Dict]]:
        """Summarize goals by type"""
        by_type = {}
        for goal in goals:
            goal_type = goal.goal_type.value
            if goal_type not in by_type:
                by_type[goal_type] = []
            by_type[goal_type].append(goal.to_dict())
        return by_type
