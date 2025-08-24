#!/usr/bin/env python3
"""
Deployment script for DB Inquiry application.
This script helps set up the application for production deployment.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_requirements():
    """Check if all requirements are installed."""
    try:
        subprocess.run([sys.executable, "-m", "pip", "check"], 
                      capture_output=True, check=True)
        print("✅ All requirements are satisfied")
        return True
    except subprocess.CalledProcessError:
        print("❌ Some requirements are missing or have conflicts")
        return False

def install_requirements():
    """Install required packages."""
    try:
        print("📦 Installing requirements...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True)
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def check_env_file():
    """Check if .env file exists and has required variables."""
    env_path = Path(".env")
    env_example_path = Path(".env.example")
    
    if not env_path.exists():
        if env_example_path.exists():
            print("⚠️  .env file not found. Copying from .env.example...")
            shutil.copy(env_example_path, env_path)
            print("📝 Please edit .env file with your actual configuration values")
            return False
        else:
            print("❌ Neither .env nor .env.example found")
            return False
    
    # Check for required variables
    required_vars = ["GOOGLE_API_KEY", "DB_PASSWORD"]
    with open(env_path, 'r') as f:
        content = f.read()
    
    missing_vars = []
    for var in required_vars:
        if f"{var}=" not in content or f"{var}=your_" in content:
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠️  Please set the following variables in .env: {', '.join(missing_vars)}")
        return False
    
    print("✅ Environment configuration looks good")
    return True

def run_tests():
    """Run basic tests to verify setup."""
    try:
        print("🧪 Running basic tests...")
        
        # Test few_shots validation
        result = subprocess.run([sys.executable, "few_shots.py"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Few-shots validation passed")
        else:
            print(f"❌ Few-shots validation failed: {result.stderr}")
            return False
        
        # Test config import
        result = subprocess.run([sys.executable, "-c", "from config import Config; print('Config import successful')"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Configuration module test passed")
        else:
            print(f"❌ Configuration test failed: {result.stderr}")
            return False
        
        return True
    except Exception as e:
        print(f"❌ Tests failed: {e}")
        return False

def create_startup_script():
    """Create a startup script for easy deployment."""
    script_content = '''#!/bin/bash
# DB Inquiry Startup Script

echo "🚀 Starting DB Inquiry application..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install/update requirements
pip install -r requirements.txt

# Run the application
streamlit run main.py --server.port 8501 --server.address 0.0.0.0
'''
    
    with open("start.sh", "w") as f:
        f.write(script_content)
    
    # Make executable on Unix systems
    try:
        os.chmod("start.sh", 0o755)
    except:
        pass  # Windows doesn't support chmod
    
    print("✅ Startup script created: start.sh")

def main():
    """Main deployment function."""
    print("🚀 DB Inquiry Deployment Setup")
    print("=" * 40)
    
    steps = [
        ("Checking Python version", check_python_version),
        ("Installing requirements", install_requirements),
        ("Checking requirements", check_requirements),
        ("Checking environment configuration", check_env_file),
        ("Running tests", run_tests),
        ("Creating startup script", create_startup_script),
    ]
    
    all_passed = True
    for step_name, step_func in steps:
        print(f"\n📋 {step_name}...")
        if not step_func():
            all_passed = False
            if step_name in ["Checking environment configuration"]:
                continue  # Non-critical for deployment
            else:
                break
    
    print("\n" + "=" * 40)
    if all_passed:
        print("🎉 Deployment setup completed successfully!")
        print("\n📝 Next steps:")
        print("1. Edit .env file with your actual configuration")
        print("2. Set up your MySQL database")
        print("3. Run: python setup_database.py (to populate sample data)")
        print("4. Run: streamlit run main.py (to start the application)")
    else:
        print("❌ Deployment setup encountered issues. Please resolve them before proceeding.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
