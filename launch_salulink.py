#!/usr/bin/env python3
"""
SaluLink Specialist Aid Documentation App Launcher
Respiratory System Conditions - PMB Compliance Tool

This script launches the SaluLink app with proper environment setup.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'streamlit',
        'pandas',
        'numpy',
        'reportlab',
        'Pillow'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 To install missing packages, run:")
        print("   pip install -r salulink_requirements.txt")
        return False
    
    return True

def check_data_files():
    """Check if required data files exist"""
    required_files = [
        "Respiratory System Condtions.csv",
        "Respiratory System Treatment.csv .csv"
    ]
    
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required data files:")
        for file in missing_files:
            print(f"   - {file}")
        print("\n💡 Please ensure both CSV files are in the project directory")
        return False
    
    return True

def setup_environment():
    """Setup the environment for running the app"""
    # Set environment variables
    os.environ['STREAMLIT_SERVER_PORT'] = '8501'
    os.environ['STREAMLIT_SERVER_ADDRESS'] = 'localhost'
    os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    # Create necessary directories
    directories = ['temp', 'exports', 'logs']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)

def launch_app():
    """Launch the Streamlit app"""
    try:
        print("🚀 Launching SaluLink Specialist Aid Documentation App...")
        print("=" * 60)
        
        # Run the Streamlit app
        cmd = [sys.executable, "-m", "streamlit", "run", "salulink_app.py"]
        
        if platform.system() == "Windows":
            subprocess.run(cmd, check=True)
        else:
            subprocess.run(cmd, check=True)
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching app: {e}")
        return False
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def main():
    """Main launcher function"""
    print("🏥 SaluLink Specialist Aid Documentation App")
    print("Respiratory System Conditions - PMB Compliance Tool")
    print("=" * 60)
    
    # Pre-flight checks
    print("🔍 Running pre-flight checks...")
    
    if not check_python_version():
        sys.exit(1)
    
    if not check_dependencies():
        sys.exit(1)
    
    if not check_data_files():
        sys.exit(1)
    
    print("✅ All checks passed!")
    
    # Setup environment
    print("⚙️ Setting up environment...")
    setup_environment()
    print("✅ Environment ready!")
    
    # Launch app
    print("\n" + "=" * 60)
    success = launch_app()
    
    if success:
        print("\n✅ App session completed successfully!")
    else:
        print("\n❌ App session ended with errors")
        sys.exit(1)

if __name__ == "__main__":
    main()
