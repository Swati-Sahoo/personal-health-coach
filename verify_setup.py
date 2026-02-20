#!/usr/bin/env python3
"""
Setup verification script for Personal Health Coach AI
Checks that all required components are properly installed and configured
"""

import os
import sys
import subprocess
from pathlib import Path

class SetupVerifier:
    """Verifies the Health Coach setup"""
    
    def __init__(self):
        self.workspace = Path(__file__).parent
        self.checks = {
            'python': False,
            'venv': False,
            'dependencies': False,
            'source_files': False,
            'configuration': False,
            'tests': False
        }
        self.errors = []
        self.warnings = []
    
    def run_all_checks(self):
        """Run all verification checks"""
        print("\n" + "="*60)
        print("Personal Health Coach - Setup Verification")
        print("="*60 + "\n")
        
        self.check_python()
        self.check_venv()
        self.check_dependencies()
        self.check_source_files()
        self.check_configuration()
        self.check_tests()
        
        self.print_results()
    
    def check_python(self):
        """Check Python version"""
        print("Checking Python version...", end=" ")
        try:
            version = sys.version_info
            if version.major >= 3 and version.minor >= 8:
                print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
                self.checks['python'] = True
            else:
                msg = f"Python 3.8+ required, found {version.major}.{version.minor}"
                self.errors.append(msg)
                print(f"✗ {msg}")
        except Exception as e:
            self.errors.append(f"Python check failed: {e}")
            print(f"✗ {e}")
    
    def check_venv(self):
        """Check virtual environment"""
        print("Checking virtual environment...", end=" ")
        try:
            venv_path = self.workspace / "venv"
            if venv_path.exists():
                print(f"✓ Found at {venv_path}")
                self.checks['venv'] = True
            else:
                msg = "Virtual environment not found. Run: python -m venv venv"
                self.warnings.append(msg)
                print(f"⚠ {msg}")
        except Exception as e:
            self.errors.append(f"venv check failed: {e}")
            print(f"✗ {e}")
    
    def check_dependencies(self):
        """Check required dependencies"""
        print("Checking dependencies...", end=" ")
        try:
            required = [
                'fastapi', 'uvicorn', 'pydantic', 'numpy', 
                'pandas', 'sklearn', 'requests', 'python-dotenv'
            ]
            
            missing = []
            for package in required:
                try:
                    __import__(package.replace('-', '_'))
                except ImportError:
                    missing.append(package)
            
            if not missing:
                print(f"✓ All {len(required)} packages installed")
                self.checks['dependencies'] = True
            else:
                msg = f"Missing packages: {', '.join(missing)}. Run: pip install -r requirements.txt"
                self.errors.append(msg)
                print(f"✗ {msg}")
        except Exception as e:
            self.errors.append(f"Dependency check failed: {e}")
            print(f"✗ {e}")
    
    def check_source_files(self):
        """Check required source files"""
        print("Checking source files...", end=" ")
        try:
            required_files = [
                'main.py',
                'config.py',
                'src/__init__.py',
                'src/agents/health_agents.py',
                'src/agents/__init__.py',
                'src/apis/wearable_api.py',
                'src/apis/__init__.py',
                'src/models/health_models.py',
                'src/models/__init__.py',
                'src/utils/scaledown_compression.py',
                'src/utils/anomaly_detection.py',
                'src/utils/goal_framework.py',
                'src/utils/__init__.py',
                'dashboard/app.py',
                'tests/test_agents.py',
                'tests/test_models.py',
                'tests/test_utils.py',
            ]
            
            missing = []
            for file_path in required_files:
                full_path = self.workspace / file_path
                if not full_path.exists():
                    missing.append(file_path)
            
            if not missing:
                print(f"✓ All {len(required_files)} source files present")
                self.checks['source_files'] = True
            else:
                msg = f"Missing files: {', '.join(missing)}"
                self.errors.append(msg)
                print(f"✗ {msg}")
        except Exception as e:
            self.errors.append(f"Source files check failed: {e}")
            print(f"✗ {e}")
    
    def check_configuration(self):
        """Check configuration files"""
        print("Checking configuration...", end=" ")
        try:
            config_exists = (self.workspace / "config.py").exists()
            env_example = (self.workspace / ".env.example").exists()
            
            if config_exists and env_example:
                print("✓ Configuration files found")
                self.checks['configuration'] = True
            else:
                msg = "Missing configuration files"
                self.warnings.append(msg)
                print(f"⚠ {msg}")
        except Exception as e:
            self.errors.append(f"Configuration check failed: {e}")
            print(f"✗ {e}")
    
    def check_tests(self):
        """Check test files"""
        print("Checking tests...", end=" ")
        try:
            tests_dir = self.workspace / "tests"
            test_files = list(tests_dir.glob("test_*.py"))
            
            if test_files:
                print(f"✓ Found {len(test_files)} test modules")
                self.checks['tests'] = True
            else:
                msg = "No test files found"
                self.warnings.append(msg)
                print(f"⚠ {msg}")
        except Exception as e:
            self.errors.append(f"Tests check failed: {e}")
            print(f"✗ {e}")
    
    def print_results(self):
        """Print verification results"""
        print("\n" + "="*60)
        print("Results Summary")
        print("="*60 + "\n")
        
        passed = sum(1 for v in self.checks.values() if v)
        total = len(self.checks)
        
        for check_name, passed_check in self.checks.items():
            status = "✓" if passed_check else "✗"
            print(f"{status} {check_name.replace('_', ' ').title()}")
        
        print(f"\nPassed: {passed}/{total}")
        
        if self.errors:
            print(f"\n❌ Errors ({len(self.errors)}):")
            for error in self.errors:
                print(f"   • {error}")
        
        if self.warnings:
            print(f"\n⚠ Warnings ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"   • {warning}")
        
        if passed == total and not self.errors:
            print("\n✅ Setup verification PASSED - Ready to run!")
            print("\nNext steps:")
            print("   1. Run tests: python -m pytest tests/ -v")
            print("   2. Start app: python main.py")
            print("   3. Visit: http://localhost:8000")
            return 0
        elif not self.errors:
            print("\n⚠ Setup has warnings but should work")
            return 0
        else:
            print("\n❌ Setup verification FAILED - Fix errors above")
            return 1

def main():
    """Main entry point"""
    verifier = SetupVerifier()
    exit_code = verifier.run_all_checks()
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
