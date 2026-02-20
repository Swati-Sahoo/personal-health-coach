"""Anomaly Detection for Health Data"""
import numpy as np
from typing import List, Dict, Tuple
from datetime import datetime
import logging
from config import ANOMALY_THRESHOLD, MIN_DATA_POINTS_FOR_ANOMALY

logger = logging.getLogger(__name__)

class AnomalyDetector:
    """Detects anomalies in health data using statistical methods"""
    
    def __init__(self, threshold: float = ANOMALY_THRESHOLD):
        """
        Initialize anomaly detector
        
        Args:
            threshold: Number of standard deviations to consider as anomaly
        """
        self.threshold = threshold
        self.min_data_points = MIN_DATA_POINTS_FOR_ANOMALY
    
    def detect_anomalies(self, 
                        metric_name: str,
                        values: List[float],
                        timestamps: List[datetime]) -> List[Dict]:
        """
        Detect anomalies in a time series
        
        Args:
            metric_name: Name of the metric (e.g., 'heart_rate')
            values: List of metric values
            timestamps: List of timestamps corresponding to values
            
        Returns:
            List of anomaly dictionaries with timestamp, value, and severity
        """
        if len(values) < self.min_data_points:
            logger.warning(f"Insufficient data for anomaly detection: {len(values)} points")
            return []
        
        anomalies = []
        values_array = np.array(values, dtype=float)
        
        # Calculate statistics
        mean = np.mean(values_array)
        std = np.std(values_array)
        
        if std == 0:
            logger.warning(f"No variance in {metric_name} data")
            return []
        
        # Detect outliers
        z_scores = np.abs((values_array - mean) / std)
        
        for i, (z_score, value, timestamp) in enumerate(zip(z_scores, values, timestamps)):
            if z_score > self.threshold:
                severity = "critical" if z_score > self.threshold * 1.5 else "warning"
                
                anomalies.append({
                    "timestamp": timestamp,
                    "metric": metric_name,
                    "value": value,
                    "expected_range": (mean - std, mean + std),
                    "z_score": float(z_score),
                    "severity": severity,
                    "description": self._get_anomaly_description(metric_name, value, mean)
                })
        
        logger.info(f"Detected {len(anomalies)} anomalies in {metric_name}")
        return anomalies
    
    def detect_multiple_anomalies(self, data: Dict[str, List[float]], 
                                 timestamps: List[datetime]) -> Dict[str, List[Dict]]:
        """
        Detect anomalies across multiple metrics
        
        Args:
            data: Dictionary of metric_name -> list of values
            timestamps: List of timestamps
            
        Returns:
            Dictionary of metric_name -> list of anomalies
        """
        all_anomalies = {}
        
        for metric_name, values in data.items():
            anomalies = self.detect_anomalies(metric_name, values, timestamps)
            if anomalies:
                all_anomalies[metric_name] = anomalies
        
        return all_anomalies
    
    def _get_anomaly_description(self, metric_name: str, value: float, mean: float) -> str:
        """Generate a description for the anomaly"""
        direction = "high" if value > mean else "low"
        return f"Unusually {direction} {metric_name}: {value:.1f}"
    
    def detect_trend_anomalies(self, values: List[float], 
                              timestamps: List[datetime]) -> List[Dict]:
        """
        Detect sudden changes or trends in data
        
        Args:
            values: List of metric values
            timestamps: List of timestamps
            
        Returns:
            List of trend anomalies
        """
        if len(values) < 3:
            return []
        
        anomalies = []
        values_array = np.array(values, dtype=float)
        
        # Calculate differences between consecutive points
        diffs = np.diff(values_array)
        mean_diff = np.mean(diffs)
        std_diff = np.std(diffs)
        
        if std_diff == 0:
            return []
        
        # Detect sudden changes
        z_scores = np.abs(diffs - mean_diff) / std_diff
        
        for i, (z_score, diff) in enumerate(zip(z_scores, diffs)):
            if z_score > self.threshold:
                anomalies.append({
                    "timestamp": timestamps[i + 1],
                    "type": "sudden_change",
                    "change_magnitude": float(diff),
                    "severity": "warning" if z_score < self.threshold * 1.5 else "critical",
                    "description": f"Sudden {'increase' if diff > 0 else 'decrease'} detected"
                })
        
        return anomalies
    
    def alert_on_critical_anomalies(self, anomalies: Dict[str, List[Dict]]) -> List[str]:
        """
        Generate alerts for critical anomalies
        
        Args:
            anomalies: Dictionary of anomalies by metric
            
        Returns:
            List of alert messages
        """
        alerts = []
        
        for metric_name, metric_anomalies in anomalies.items():
            for anomaly in metric_anomalies:
                if anomaly.get("severity") == "critical":
                    alert = f"CRITICAL: {metric_name} = {anomaly['value']:.1f} " \
                           f"(Expected: {anomaly['expected_range']})"
                    alerts.append(alert)
                    logger.warning(alert)
        
        return alerts
