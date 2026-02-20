"""Gemini API integration utilities"""
import logging
from typing import Optional
import google.generativeai as genai
from config import GEMINI_API_KEY

logger = logging.getLogger(__name__)

# Configure Gemini API
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    logger.info("Gemini API configured successfully")
else:
    logger.warning("GEMINI_API_KEY not configured. Set it in .env file.")

class GeminiHealthCoach:
    """Wrapper for Gemini API calls for health coaching"""
    
    def __init__(self, model_name: str = "gemini-pro"):
        """Initialize Gemini model"""
        self.model = genai.GenerativeModel(model_name)
        self.model_name = model_name
    
    def generate_nutrition_recommendations(self, user_profile: dict, nutrition_data: list) -> str:
        """Generate nutrition recommendations using Gemini"""
        try:
            prompt = f"""
            Based on the following user profile and nutrition data, provide personalized nutrition recommendations:
            
            User Profile:
            - Age: {user_profile.get('age', 'N/A')}
            - Weight (kg): {user_profile.get('weight_kg', 'N/A')}
            - Height (cm): {user_profile.get('height_cm', 'N/A')}
            - Activity Level: {user_profile.get('activity_level', 'N/A')}
            
            Recent Nutrition Data (last 7 days):
            {self._format_nutrition_data(nutrition_data)}
            
            Please provide:
            1. Analysis of current nutrition patterns
            2. 3-5 specific recommendations for improvement
            3. Sample meal ideas for the next week
            4. Estimated health benefits if recommendations are followed
            
            Format your response in clear sections.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating nutrition recommendations: {e}")
            return ""
    
    def generate_exercise_recommendations(self, user_profile: dict, exercise_data: list) -> str:
        """Generate exercise recommendations using Gemini"""
        try:
            prompt = f"""
            Based on the following user profile and exercise history, provide personalized exercise recommendations:
            
            User Profile:
            - Age: {user_profile.get('age', 'N/A')}
            - Fitness Level: {user_profile.get('fitness_level', 'N/A')}
            - Fitness Goals: {user_profile.get('fitness_goals', [])}
            
            Exercise History (last 7 days):
            {self._format_exercise_data(exercise_data)}
            
            Please provide:
            1. Assessment of current fitness level based on activity
            2. Personalized weekly workout plan (7 days)
            3. Specific exercises for each day with duration and intensity
            4. Progressive targets for the next 4 weeks
            5. Recovery and rest recommendations
            
            Format your response in clear sections.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating exercise recommendations: {e}")
            return ""
    
    def generate_sleep_recommendations(self, user_profile: dict, sleep_data: list) -> str:
        """Generate sleep recommendations using Gemini"""
        try:
            prompt = f"""
            Based on the following user profile and sleep data, provide personalized sleep recommendations:
            
            User Profile:
            - Age: {user_profile.get('age', 'N/A')}
            - Typical Wake Time: {user_profile.get('wake_time', 'N/A')}
            
            Sleep Data (last 7 days):
            {self._format_sleep_data(sleep_data)}
            
            Please provide:
            1. Analysis of sleep patterns and quality
            2. 5-7 specific sleep hygiene recommendations
            3. Optimal sleep schedule suggestion
            4. Pre-sleep routine recommendations
            5. Factors that might be affecting sleep quality
            
            Format your response in clear sections.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating sleep recommendations: {e}")
            return ""
    
    def generate_health_summary(self, user_profile: dict, all_metrics: dict) -> str:
        """Generate comprehensive health summary"""
        try:
            prompt = f"""
            Generate a comprehensive health summary and recommendations based on:
            
            User Profile:
            {self._format_dict(user_profile)}
            
            Health Metrics:
            {self._format_dict(all_metrics)}
            
            Please provide:
            1. Overall health assessment
            2. Key strengths in health metrics
            3. Areas needing attention
            4. Top 3 priorities for improvement
            5. Motivational message and action plan
            
            Format your response in clear, actionable sections.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating health summary: {e}")
            return ""
    
    def generate_doctor_visit_summary(self, user_profile: dict, health_data: dict) -> str:
        """Generate summary for doctor visit"""
        try:
            prompt = f"""
            Generate a concise health summary to bring to a doctor's appointment based on:
            
            User Profile:
            {self._format_dict(user_profile)}
            
            Health Data (last 30 days):
            {self._format_dict(health_data)}
            
            Please provide:
            1. Key health metrics summary
            2. Notable health trends
            3. Any concerning patterns or anomalies
            4. Suggested questions to ask the doctor
            5. Any lifestyle changes attempted recently
            
            Keep it concise (under 500 words) and well-organized.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating doctor visit summary: {e}")
            return ""
    
    @staticmethod
    def _format_nutrition_data(data: list) -> str:
        """Format nutrition data for prompt"""
        if not data:
            return "No nutrition data available"
        
        summary = []
        for day in data:
            summary.append(
                f"- Calories: {day.get('calories', 0)}, "
                f"Protein: {day.get('protein', 0)}g, "
                f"Carbs: {day.get('carbs', 0)}g, "
                f"Fat: {day.get('fat', 0)}g"
            )
        return "\n".join(summary)
    
    @staticmethod
    def _format_exercise_data(data: list) -> str:
        """Format exercise data for prompt"""
        if not data:
            return "No exercise data available"
        
        summary = []
        for workout in data:
            summary.append(
                f"- {workout.get('type', 'Unknown')}: "
                f"{workout.get('duration_minutes', 0)} min, "
                f"{workout.get('calories_burned', 0)} cal"
            )
        return "\n".join(summary)
    
    @staticmethod
    def _format_sleep_data(data: list) -> str:
        """Format sleep data for prompt"""
        if not data:
            return "No sleep data available"
        
        summary = []
        for night in data:
            summary.append(
                f"- Total: {night.get('total_minutes', 0)} min, "
                f"Quality: {night.get('quality_score', 0)}/10, "
                f"Deep Sleep: {night.get('deep_sleep_minutes', 0)} min"
            )
        return "\n".join(summary)
    
    @staticmethod
    def _format_dict(data: dict) -> str:
        """Format dictionary for prompt"""
        lines = []
        for key, value in data.items():
            lines.append(f"- {key}: {value}")
        return "\n".join(lines) if lines else "No data available"
