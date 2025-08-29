#!/usr/bin/env python3
"""
AI Fashion Stylist - Startup Script
A simple script to run the fashion stylist application with proper setup.
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import flask
        import pandas
        import numpy
        import requests
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def setup_environment():
    """Setup environment variables"""
    os.environ['FLASK_ENV'] = 'development'
    os.environ['FLASK_DEBUG'] = '1'
    print("✅ Environment configured")

def main():
    """Main function to start the application"""
    print("🚀 AI Fashion Stylist - Starting up...")
    print("=" * 50)
    
    # Check Python version
    check_python_version()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Setup environment
    setup_environment()
    
    print("\n🎨 Starting the Fashion Stylist application...")
    print("📍 The application will be available at: http://localhost:5000")
    print("🔧 API endpoints:")
    print("   POST /recommend - Get outfit recommendations")
    print("   POST /alternative - Get alternative items")
    print("   POST /feedback - Save user feedback")
    print("   GET /analytics - Get usage analytics")
    print("   GET /health - Health check")
    print("\n" + "=" * 50)
    
    # Import and run the Flask app
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 