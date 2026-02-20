"""Wearable API integrations"""
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import json
from config import FITBIT_CLIENT_ID, FITBIT_CLIENT_SECRET, APPLE_HEALTH_API_KEY
import logging

logger = logging.getLogger(__name__)

class WearableAPIBase:
    """Base class for wearable integrations"""
    
    def __init__(self):
        self.client_id = ""
        self.client_secret = ""
        self.access_token = ""
    
    def authenticate(self):
        """Authenticate with wearable API"""
        raise NotImplementedError
    
    def get_daily_summary(self, date: str) -> Dict:
        """Get daily health summary"""
        raise NotImplementedError
    
    def get_heart_rate(self, date: str) -> List[Dict]:
        """Get heart rate data"""
        raise NotImplementedError
    
    def get_sleep_data(self, date: str) -> Dict:
        """Get sleep data"""
        raise NotImplementedError
    
    def get_activity_data(self, date: str) -> Dict:
        """Get activity/step data"""
        raise NotImplementedError

class FitbitAPI(WearableAPIBase):
    """Fitbit API Integration"""
    
    BASE_URL = "https://api.fitbit.com/1"
    
    def __init__(self):
        super().__init__()
        self.client_id = FITBIT_CLIENT_ID
        self.client_secret = FITBIT_CLIENT_SECRET
        self.access_token = None
        self.user_id = None
    
    def authenticate(self, auth_code: str) -> bool:
        """Authenticate with Fitbit using authorization code"""
        try:
            url = "https://api.fitbit.com/oauth2/token"
            headers = {"Content-Type": "application/x-www-form-urlencoded"}
            data = {
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "code": auth_code,
                "grant_type": "authorization_code",
                "redirect_uri": "http://localhost:5000/fitbit/callback"
            }
            
            response = requests.post(url, headers=headers, data=data)
            if response.status_code == 200:
                token_data = response.json()
                self.access_token = token_data.get("access_token")
                self.user_id = token_data.get("user_id")
                logger.info(f"Fitbit authentication successful for user {self.user_id}")
                return True
            else:
                logger.error(f"Fitbit authentication failed: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Fitbit authentication error: {e}")
            return False
    
    def _get_header(self) -> Dict:
        """Get authorization header"""
        return {"Authorization": f"Bearer {self.access_token}"}
    
    def get_daily_summary(self, date: str) -> Dict:
        """Get daily health summary from Fitbit"""
        try:
            url = f"{self.BASE_URL}/user/{self.user_id}/activities/date/{date}.json"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.warning(f"Failed to get Fitbit daily summary: {response.status_code}")
                return {}
        except Exception as e:
            logger.error(f"Error getting Fitbit daily summary: {e}")
            return {}
    
    def get_heart_rate(self, date: str) -> List[Dict]:
        """Get intraday heart rate data"""
        try:
            url = f"{self.BASE_URL}/user/{self.user_id}/activities/heart/date/{date}/1d/1min.json"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                data = response.json()
                return data.get("activities-heart-intraday", {}).get("dataset", [])
            else:
                return []
        except Exception as e:
            logger.error(f"Error getting Fitbit heart rate: {e}")
            return []
    
    def get_sleep_data(self, date: str) -> Dict:
        """Get sleep data from Fitbit"""
        try:
            url = f"{self.BASE_URL}/user/{self.user_id}/sleep/date/{date}.json"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                return response.json()
            else:
                return {}
        except Exception as e:
            logger.error(f"Error getting Fitbit sleep data: {e}")
            return {}
    
    def get_activity_data(self, date: str) -> Dict:
        """Get activity and step data"""
        try:
            summary = self.get_daily_summary(date)
            return {
                "steps": summary.get("summary", {}).get("steps", 0),
                "distance": summary.get("summary", {}).get("distance", 0),
                "active_minutes": summary.get("summary", {}).get("activeMinutes", 0),
                "calories_burned": summary.get("summary", {}).get("caloriesBurned", 0),
            }
        except Exception as e:
            logger.error(f"Error getting Fitbit activity data: {e}")
            return {}

class AppleHealthAPI(WearableAPIBase):
    """Apple Health API Integration"""
    
    BASE_URL = "https://api.healthkit.apple.com/v1"
    
    def __init__(self):
        super().__init__()
        self.api_key = APPLE_HEALTH_API_KEY
        self.access_token = None
    
    def authenticate(self) -> bool:
        """Authenticate with Apple Health"""
        try:
            # Apple Health uses OAuth 2.0
            # This is a placeholder for actual Apple HealthKit authentication
            self.access_token = self.api_key
            logger.info("Apple Health authentication successful")
            return True
        except Exception as e:
            logger.error(f"Apple Health authentication error: {e}")
            return False
    
    def _get_header(self) -> Dict:
        """Get authorization header"""
        return {"Authorization": f"Bearer {self.access_token}"}
    
    def get_daily_summary(self, date: str) -> Dict:
        """Get daily health summary from Apple Health"""
        try:
            url = f"{self.BASE_URL}/health-summary/{date}"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.warning(f"Failed to get Apple Health daily summary: {response.status_code}")
                return {}
        except Exception as e:
            logger.error(f"Error getting Apple Health daily summary: {e}")
            return {}
    
    def get_heart_rate(self, date: str) -> List[Dict]:
        """Get heart rate data"""
        try:
            url = f"{self.BASE_URL}/samples/heart-rate?date={date}"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                return response.json().get("results", [])
            else:
                return []
        except Exception as e:
            logger.error(f"Error getting Apple Health heart rate: {e}")
            return []
    
    def get_sleep_data(self, date: str) -> Dict:
        """Get sleep data"""
        try:
            url = f"{self.BASE_URL}/samples/sleep?date={date}"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                return response.json()
            else:
                return {}
        except Exception as e:
            logger.error(f"Error getting Apple Health sleep data: {e}")
            return {}
    
    def get_activity_data(self, date: str) -> Dict:
        """Get activity data"""
        try:
            url = f"{self.BASE_URL}/samples/activity?date={date}"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "steps": data.get("steps", 0),
                    "distance": data.get("distance", 0),
                    "active_minutes": data.get("active_minutes", 0),
                    "calories_burned": data.get("energy_burned", 0),
                }
            else:
                return {}
        except Exception as e:
            logger.error(f"Error getting Apple Health activity data: {e}")
            return {}

class GoogleFitAPI(WearableAPIBase):
    """Google Fit API Integration"""
    
    BASE_URL = "https://www.googleapis.com/fitness/v1"
    
    def __init__(self):
        super().__init__()
        self.client_id = ""
        self.client_secret = ""
        self.access_token = None
    
    def authenticate(self, auth_code: str) -> bool:
        """Authenticate with Google Fit"""
        try:
            url = "https://www.googleapis.com/oauth2/v4/token"
            headers = {"Content-Type": "application/x-www-form-urlencoded"}
            data = {
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "code": auth_code,
                "grant_type": "authorization_code",
                "redirect_uri": "http://localhost:8000/google-fit/callback"
            }
            
            response = requests.post(url, headers=headers, data=data)
            if response.status_code == 200:
                token_data = response.json()
                self.access_token = token_data.get("access_token")
                logger.info("Google Fit authentication successful")
                return True
            else:
                logger.error(f"Google Fit authentication failed: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Google Fit authentication error: {e}")
            return False
    
    def _get_header(self) -> Dict:
        """Get authorization header"""
        return {"Authorization": f"Bearer {self.access_token}"}
    
    def get_daily_summary(self, date: str) -> Dict:
        """Get daily health summary from Google Fit"""
        try:
            url = f"{self.BASE_URL}/users/me/dataset:aggregate"
            response = requests.get(url, headers=self._get_header())
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.warning(f"Failed to get Google Fit daily summary: {response.status_code}")
                return {}
        except Exception as e:
            logger.error(f"Error getting Google Fit daily summary: {e}")
            return {}
    
    def get_heart_rate(self, date: str) -> List[Dict]:
        """Get heart rate data"""
        try:
            url = f"{self.BASE_URL}/users/me/dataset:read"
            return []
        except Exception as e:
            logger.error(f"Error getting Google Fit heart rate: {e}")
            return []
    
    def get_sleep_data(self, date: str) -> Dict:
        """Get sleep data"""
        try:
            return {}
        except Exception as e:
            logger.error(f"Error getting Google Fit sleep data: {e}")
            return {}
    
    def get_activity_data(self, date: str) -> Dict:
        """Get activity data"""
        try:
            return {
                "steps": 0,
                "distance": 0,
                "active_minutes": 0,
                "calories_burned": 0,
            }
        except Exception as e:
            logger.error(f"Error getting Google Fit activity data: {e}")
            return {}

class WearableIntegrationManager:
    """Manages multiple wearable integrations"""
    
    def __init__(self):
        self.fitbit = FitbitAPI()
        self.apple_health = AppleHealthAPI()
        self.google_fit = GoogleFitAPI()
        self.integrations = {
            "fitbit": self.fitbit,
            "apple_health": self.apple_health,
            "google_fit": self.google_fit
        }
    
    def get_available_devices(self) -> Dict[str, bool]:
        """Get list of available integrations"""
        return {
            "fitbit": self.fitbit.access_token is not None,
            "apple_health": self.apple_health.access_token is not None
        }
    
    def get_aggregated_data(self, date: str) -> Dict:
        """Get aggregated data from all connected devices"""
        aggregated = {
            "date": date,
            "sources": {},
            "aggregated": {}
        }
        
        # Get from Fitbit if available
        if self.fitbit.access_token:
            aggregated["sources"]["fitbit"] = self.fitbit.get_daily_summary(date)
        
        # Get from Apple Health if available
        if self.apple_health.access_token:
            aggregated["sources"]["apple_health"] = self.apple_health.get_daily_summary(date)
        
        return aggregated
