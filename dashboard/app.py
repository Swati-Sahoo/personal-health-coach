"""Dashboard application for health monitoring"""
import json
from datetime import datetime, timedelta
from typing import Dict, List

class HealthDashboard:
    """Health monitoring dashboard"""
    
    def __init__(self):
        self.last_updated = None
    
    def generate_dashboard_data(self, user_data: Dict) -> Dict:
        """
        Generate comprehensive dashboard data
        
        Args:
            user_data: User's health data
            
        Returns:
            Dictionary with dashboard metrics
        """
        return {
            "timestamp": datetime.now().isoformat(),
            "overview": self._get_overview(user_data),
            "daily_metrics": self._get_daily_metrics(user_data),
            "weekly_trends": self._get_weekly_trends(user_data),
            "goals_progress": self._get_goals_progress(user_data),
            "recommendations": self._get_recommendations(user_data),
            "alerts": self._get_alerts(user_data)
        }
    
    def _get_overview(self, user_data: Dict) -> Dict:
        """Get overview metrics"""
        return {
            "steps_today": user_data.get("steps", 0),
            "calories_burned": user_data.get("calories_burned", 0),
            "active_minutes": user_data.get("active_minutes", 0),
            "sleep_last_night": user_data.get("sleep_hours", 0),
            "water_intake_ml": user_data.get("water_ml", 0),
            "resting_heart_rate": user_data.get("resting_hr", 0)
        }
    
    def _get_daily_metrics(self, user_data: Dict) -> Dict:
        """Get daily metric comparisons"""
        return {
            "steps": {
                "current": user_data.get("steps", 0),
                "goal": 10000,
                "percentage": min((user_data.get("steps", 0) / 10000) * 100, 100)
            },
            "calories": {
                "burned": user_data.get("calories_burned", 0),
                "consumed": user_data.get("calories_consumed", 0),
                "goal": 2000
            },
            "water": {
                "current_ml": user_data.get("water_ml", 0),
                "goal_ml": 2000,
                "percentage": min((user_data.get("water_ml", 0) / 2000) * 100, 100)
            },
            "sleep": {
                "current_hours": user_data.get("sleep_hours", 0),
                "goal_hours": 8,
                "quality_score": user_data.get("sleep_quality", 0)
            }
        }
    
    def _get_weekly_trends(self, user_data: Dict) -> Dict:
        """Get weekly trend data"""
        return {
            "steps_trend": [8500, 9200, 10500, 9800, 11200, 10000, 9500],
            "sleep_trend": [7.2, 7.5, 8.1, 6.9, 8.3, 8.0, 7.8],
            "calories_trend": [1950, 2100, 2050, 1900, 2200, 2000, 1850],
            "heart_rate_trend": [62, 61, 60, 63, 59, 62, 61]
        }
    
    def _get_goals_progress(self, user_data: Dict) -> List[Dict]:
        """Get goals progress"""
        goals = user_data.get("goals", {})
        
        return [
            {
                "goal": goal_name,
                "progress_percent": goal_data.get("progress_percent", 0),
                "status": goal_data.get("status", "in_progress"),
                "current": goal_data.get("current", 0),
                "target": goal_data.get("target", 0)
            }
            for goal_name, goal_data in goals.items()
        ]
    
    def _get_recommendations(self, user_data: Dict) -> List[Dict]:
        """Get AI recommendations"""
        return [
            {
                "priority": "high",
                "category": "nutrition",
                "title": "Increase Protein Intake",
                "description": "Your protein intake is below recommended levels",
                "action": "Add lean meat, fish, or plant-based proteins to each meal"
            },
            {
                "priority": "medium",
                "category": "exercise",
                "title": "Extend Exercise Duration",
                "description": "You're on track but could benefit from longer sessions",
                "action": "Gradually increase workout duration by 5-10 minutes"
            },
            {
                "priority": "high",
                "category": "sleep",
                "title": "Improve Sleep Consistency",
                "description": "Your sleep pattern is irregular",
                "action": "Set a consistent bedtime and stick to it"
            }
        ]
    
    def _get_alerts(self, user_data: Dict) -> List[Dict]:
        """Get health alerts"""
        alerts = []
        
        if user_data.get("steps", 0) < 5000:
            alerts.append({
                "severity": "warning",
                "message": "Low activity today. Try to take more steps!"
            })
        
        if user_data.get("sleep_hours", 0) < 6:
            alerts.append({
                "severity": "critical",
                "message": "Inadequate sleep. Prioritize rest tomorrow."
            })
        
        if user_data.get("water_ml", 0) < 1000:
            alerts.append({
                "severity": "warning",
                "message": "Low water intake. Stay hydrated!"
            })
        
        return alerts
    
    def get_html_template(self) -> str:
        """Get HTML template for web dashboard"""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Personal Health Coach - Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        header {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 30px;
        }
        
        h1 {
            color: #333;
            margin-bottom: 5px;
        }
        
        .subtitle {
            color: #666;
            font-size: 14px;
        }
        
        .dashboard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .metric {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        
        .metric-label {
            color: #666;
            font-size: 14px;
        }
        
        .metric-value {
            font-size: 24px;
            font-weight: bold;
            color: #667eea;
        }
        
        .progress-bar {
            background: #eee;
            height: 8px;
            border-radius: 4px;
            overflow: hidden;
            margin-top: 10px;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea, #764ba2);
            transition: width 0.3s ease;
        }
        
        .alert {
            padding: 12px;
            border-radius: 5px;
            margin-bottom: 10px;
            font-size: 14px;
        }
        
        .alert.warning {
            background: #fff3cd;
            color: #856404;
            border-left: 4px solid #ffc107;
        }
        
        .alert.critical {
            background: #f8d7da;
            color: #721c24;
            border-left: 4px solid #dc3545;
        }
        
        .goals-section {
            margin-top: 30px;
        }
        
        .goal-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px;
            border-bottom: 1px solid #eee;
        }
        
        .goal-item:last-child {
            border-bottom: none;
        }
        
        .recommendations {
            margin-top: 30px;
        }
        
        .recommendation {
            background: #f0f4ff;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 10px;
            border-left: 4px solid #667eea;
        }
        
        .footer {
            text-align: center;
            color: white;
            margin-top: 30px;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Personal Health Coach AI</h1>
            <p class="subtitle">Your personalized health monitoring and improvement companion</p>
        </header>
        
        <div class="dashboard-grid" id="metrics"></div>
        
        <div class="card goals-section">
            <h2>Today's Goals</h2>
            <div id="goals"></div>
        </div>
        
        <div class="card recommendations">
            <h2>AI Recommendations</h2>
            <div id="recommendations"></div>
        </div>
        
        <div class="footer">
            <p>Personal Health Coach AI • Powered by Advanced Analytics</p>
            <p>Last updated: <span id="timestamp"></span></p>
        </div>
    </div>
    
    <script>
        // Load dashboard data from API
        async function loadDashboard() {
            try {
                const response = await fetch('/api/v1/dashboard-data');
                const data = await response.json();
                
                document.getElementById('timestamp').textContent = new Date().toLocaleString();
                
                // Populate metrics
                const metricsHtml = Object.entries(data.daily_metrics)
                    .map(([key, value]) => `
                        <div class="card">
                            <div class="metric">
                                <span class="metric-label">${key.replace('_', ' ').toUpperCase()}</span>
                                <span class="metric-value">${value.current || value.current_hours || 0}</span>
                            </div>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: ${value.percentage || 0}%"></div>
                            </div>
                        </div>
                    `).join('');
                
                document.getElementById('metrics').innerHTML = metricsHtml;
                
                // Populate recommendations
                const recsHtml = data.recommendations
                    .map(rec => `
                        <div class="recommendation">
                            <strong>${rec.title}</strong>
                            <p>${rec.description}</p>
                            <small>Action: ${rec.action}</small>
                        </div>
                    `).join('');
                
                document.getElementById('recommendations').innerHTML = recsHtml;
                
            } catch (error) {
                console.error('Error loading dashboard:', error);
            }
        }
        
        // Load dashboard when page loads
        window.addEventListener('load', loadDashboard);
        
        // Refresh every 5 minutes
        setInterval(loadDashboard, 5 * 60 * 1000);
    </script>
</body>
</html>
"""
