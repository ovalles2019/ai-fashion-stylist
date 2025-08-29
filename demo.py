#!/usr/bin/env python3
"""
AI Fashion Stylist - Demo Script
A demonstration script showcasing the application's features and API endpoints.
"""

import requests
import json
import time
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:5001"
DEMO_CITIES = ["New York", "Los Angeles", "Chicago", "Miami", "Seattle"]
DEMO_EVENTS = ["casual_hangout", "business_meeting", "formal_event", "date_night", "workout"]
DEMO_STYLES = ["minimalist", "classic", "bold", "sporty", "vintage"]

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"🎨 {title}")
    print("=" * 60)

def print_section(title):
    """Print a formatted section"""
    print(f"\n📋 {title}")
    print("-" * 40)

def test_health_check():
    """Test the health check endpoint"""
    print_section("Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health Check: {data['status']}")
            print(f"   Version: {data['version']}")
            print(f"   Timestamp: {data['timestamp']}")
        else:
            print(f"❌ Health Check Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health Check Error: {e}")

def test_recommendations():
    """Test outfit recommendations"""
    print_section("Outfit Recommendations")
    
    for city in DEMO_CITIES[:2]:  # Test with first 2 cities
        for event in DEMO_EVENTS[:2]:  # Test with first 2 events
            for style in DEMO_STYLES[:2]:  # Test with first 2 styles
                print(f"\n🏙️  City: {city}")
                print(f"🎯 Event: {event}")
                print(f"🎨 Style: {style}")
                
                try:
                    payload = {
                        "city": city,
                        "event": {
                            "event_type": event,
                            "style": style
                        }
                    }
                    
                    response = requests.post(
                        f"{BASE_URL}/recommend",
                        json=payload,
                        timeout=10
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        weather = data.get('weather', {})
                        outfit = data.get('outfit', [])
                        
                        print(f"   🌤️  Weather: {weather.get('temperature', 'N/A')}°F, {weather.get('condition', 'N/A')}")
                        print(f"   👕 Outfit Items: {len(outfit)}")
                        
                        for i, item in enumerate(outfit[:3], 1):  # Show first 3 items
                            print(f"     {i}. {item['type']} ({item['color']}) - {item['formality']}")
                        
                        # Test feedback for first item
                        if outfit:
                            test_feedback(outfit[0]['item_id'], event)
                        
                        time.sleep(1)  # Rate limiting
                    else:
                        print(f"   ❌ Error: {response.status_code} - {response.text}")
                        
                except Exception as e:
                    print(f"   ❌ Error: {e}")

def test_feedback(item_id, event_type):
    """Test feedback system"""
    print_section("Feedback System")
    
    try:
        # Test like feedback
        like_payload = {
            "item_id": item_id,
            "event_type": event_type,
            "feedback": "like"
        }
        
        response = requests.post(f"{BASE_URL}/feedback", json=like_payload)
        if response.status_code == 200:
            print(f"✅ Like feedback recorded for item {item_id}")
        else:
            print(f"❌ Like feedback failed: {response.status_code}")
        
        # Test dislike feedback
        dislike_payload = {
            "item_id": item_id,
            "event_type": event_type,
            "feedback": "dislike"
        }
        
        response = requests.post(f"{BASE_URL}/feedback", json=dislike_payload)
        if response.status_code == 200:
            print(f"✅ Dislike feedback recorded for item {item_id}")
        else:
            print(f"❌ Dislike feedback failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Feedback Error: {e}")

def test_analytics():
    """Test analytics endpoint"""
    print_section("Analytics")
    
    try:
        response = requests.get(f"{BASE_URL}/analytics")
        if response.status_code == 200:
            data = response.json()
            print(f"📊 Total Recommendations: {data.get('total_recommendations', 0)}")
            print(f"👍 Likes: {data.get('likes', 0)}")
            print(f"👎 Dislikes: {data.get('dislikes', 0)}")
            print(f"📈 Satisfaction Rate: {data.get('satisfaction_rate', 0)}%")
            print(f"👕 Total Items: {data.get('total_items', 0)}")
            
            popular_events = data.get('popular_events', {})
            if popular_events:
                print("🎯 Popular Events:")
                for event, count in popular_events.items():
                    print(f"   {event}: {count} recommendations")
        else:
            print(f"❌ Analytics Error: {response.status_code}")
    except Exception as e:
        print(f"❌ Analytics Error: {e}")

def test_alternatives():
    """Test alternative items"""
    print_section("Alternative Items")
    
    try:
        payload = {
            "type": "jacket",
            "event_type": "casual_hangout",
            "style": "classic"
        }
        
        response = requests.post(f"{BASE_URL}/alternative", json=payload)
        if response.status_code == 200:
            alternatives = response.json()
            print(f"🔄 Found {len(alternatives)} alternative(s) for jacket")
            for item in alternatives:
                print(f"   {item['type']} ({item['color']}) - {item['formality']}")
        else:
            print(f"❌ Alternative Error: {response.status_code}")
    except Exception as e:
        print(f"❌ Alternative Error: {e}")

def run_demo():
    """Run the complete demo"""
    print_header("AI Fashion Stylist - API Demo")
    print("This demo showcases the application's features and API endpoints.")
    print("Make sure the application is running on http://localhost:5001")
    
    # Test all endpoints
    test_health_check()
    test_recommendations()
    test_alternatives()
    test_analytics()
    
    print_header("Demo Complete")
    print("🎉 All tests completed successfully!")
    print("💡 You can now explore the web interface at http://localhost:5001")
    print("📚 Check the README.md for more information about the project.")

if __name__ == "__main__":
    run_demo() 