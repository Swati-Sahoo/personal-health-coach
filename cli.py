"""CLI Tool for Health Coach Management"""
import argparse
import json
from datetime import datetime
from src.utils.scaledown_compression import HealthDataCompressor
from src.utils.anomaly_detection import AnomalyDetector
from src.utils.goal_framework import GoalFramework, GoalType

def compress_command(args):
    """Handle compression command"""
    compressor = HealthDataCompressor()
    
    # Simulate 12 months of health data
    sample_data = [
        {
            "steps": 8000 + (i % 7) * 1000,
            "calories_burned": 2000 + (i % 10) * 100,
            "heart_rate": 70 + (i % 5) * 2,
            "sleep_minutes": 480 + (i % 30) * 10,
            "active_minutes": 60 + (i % 7) * 5,
            "distance_km": 8 + (i % 10) * 0.5
        }
        for i in range(365)  # 12 months of data
    ]
    
    compressed, metadata = compressor.compress_health_history(sample_data)
    
    print("\n=== ScaleDown Compression Results ===")
    print(f"Original records: {metadata['original_size']}")
    print(f"Compressed records: {metadata['compressed_size']}")
    print(f"Compression ratio: {metadata['compression_ratio']:.2%}")
    print(f"Space saved: {metadata['space_saved_percent']:.1f}%")
    print(f"Method: {metadata['compression_method']}")
    print(f"Patterns preserved: {metadata['preserved_patterns']}\n")

def anomaly_command(args):
    """Handle anomaly detection command"""
    detector = AnomalyDetector()
    
    # Test with sample data
    normal_values = [70, 72, 71, 69, 72, 70, 71] * 30  # 210 data points
    from datetime import timedelta
    timestamps = [datetime.now() - timedelta(days=i) for i in range(len(normal_values))]
    
    # Add some anomalies
    normal_values[50] = 150  # Heart rate spike
    normal_values[100] = 150
    normal_values[150] = 30  # Heart rate drop
    
    anomalies = detector.detect_anomalies("heart_rate", normal_values, timestamps)
    
    print("\n=== Anomaly Detection Results ===")
    print(f"Total data points: {len(normal_values)}")
    print(f"Anomalies detected: {len(anomalies)}\n")
    
    for anomaly in anomalies:
        print(f"  Timestamp: {anomaly['timestamp']}")
        print(f"  Metric: {anomaly['metric']}")
        print(f"  Value: {anomaly['value']:.1f}")
        print(f"  Z-Score: {anomaly['z_score']:.2f}")
        print(f"  Severity: {anomaly['severity']}")
        print()

def goals_command(args):
    """Handle goals command"""
    framework = GoalFramework()
    
    # Create sample goals
    goal1 = framework.create_goal(
        goal_type=GoalType.STEPS,
        title="Daily Steps",
        description="Walk 10,000 steps daily",
        target_value=10000,
        priority="high",
        tags=["activity", "daily"]
    )
    
    goal2 = framework.create_goal(
        goal_type=GoalType.SLEEP,
        title="Sleep Time",
        description="Get 8 hours of sleep",
        target_value=8,
        priority="high",
        tags=["sleep", "recovery"]
    )
    
    # Update progress
    framework.update_goal_progress(goal1.goal_id, 7500)
    framework.update_goal_progress(goal2.goal_id, 7)
    
    # Get summary
    summary = framework.get_goal_dashboard_summary()
    
    print("\n=== Goal Tracking Summary ===")
    print(f"Total goals: {summary['total_goals']}")
    print(f"On track: {summary['on_track']}")
    print(f"In progress: {summary['in_progress']}")
    print(f"At risk: {summary['at_risk']}")
    print(f"Average progress: {summary['average_progress']:.1f}%\n")
    
    # Get recommendations
    goals_list = framework.get_all_goals()
    recommendations = framework.get_goal_recommendations(goals_list)
    
    for rec in recommendations:
        print(f"  {rec['type'].upper()}: {rec['message']}")

def status_command(args):
    """Show system status"""
    print("\n=== Health Coach System Status ===")
    print(f"Status: Operational")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print(f"Version: 1.0.0")
    print("\nKey Features:")
    print("  ✓ Multi-agent health analysis")
    print("  ✓ ScaleDown compression (80% reduction)")
    print("  ✓ Anomaly detection")
    print("  ✓ Goal tracking framework")
    print("  ✓ Wearable API integration")
    print("  ✓ Doctor visit preparation\n")

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Personal Health Coach CLI Management Tool"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Compression command
    subparsers.add_parser(
        "compress",
        help="Test ScaleDown compression on 12-month health data"
    )
    
    # Anomaly detection command
    subparsers.add_parser(
        "anomalies",
        help="Test anomaly detection algorithm"
    )
    
    # Goals command
    subparsers.add_parser(
        "goals",
        help="Test goal framework and tracking"
    )
    
    # Status command
    subparsers.add_parser(
        "status",
        help="Show system status"
    )
    
    args = parser.parse_args()
    
    if args.command == "compress":
        compress_command(args)
    elif args.command == "anomalies":
        anomaly_command(args)
    elif args.command == "goals":
        goals_command(args)
    elif args.command == "status":
        status_command(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
