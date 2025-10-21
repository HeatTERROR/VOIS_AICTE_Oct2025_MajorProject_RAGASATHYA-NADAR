#!/usr/bin/env python3
"""
Netflix Content Analysis Dashboard Launcher
This script launches the Streamlit Netflix analysis dashboard
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'pandas', 'numpy', 'plotly', 
        'matplotlib', 'seaborn', 'altair', 'streamlit_option_menu'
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
        print("\n💡 Install missing packages with:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def check_data_file():
    """Check if the Netflix dataset exists"""
    if not os.path.exists('Netflix Dataset.csv'):
        print("❌ Netflix Dataset.csv not found!")
        print("💡 Please ensure the dataset file is in the same directory as this script.")
        return False
    return True

def main():
    """Main launcher function"""
    print("🎬 Netflix Content Analysis Dashboard Launcher")
    print("=" * 50)
    
    # Check requirements
    print("🔍 Checking requirements...")
    if not check_requirements():
        sys.exit(1)
    
    # Check data file
    print("📊 Checking dataset...")
    if not check_data_file():
        sys.exit(1)
    
    print("✅ All checks passed!")
    print("🚀 Launching Netflix Analysis Dashboard...")
    print("🌐 The dashboard will open in your default browser")
    print("📱 If it doesn't open automatically, go to: http://localhost:8501")
    print("\n" + "=" * 50)
    
    try:
        # Launch Streamlit app
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'netflix_analysis.py',
            '--server.port', '8501',
            '--server.address', 'localhost'
        ])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"❌ Error launching dashboard: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
