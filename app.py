from flask import Flask, request, jsonify, render_template, request as flask_request
from recommender import recommend_outfit, get_alternative_item
from weather import get_weather
from datetime import datetime
import csv
import os
import logging
from functools import wraps

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Error handling decorator
def handle_errors(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {f.__name__}: {str(e)}")
            return jsonify({"error": "An unexpected error occurred", "details": str(e)}), 500
    return decorated_function

# --- Frontend Routes ---

@app.route("/", methods=["GET"])
def home():
    """Main application page"""
    return render_template("index.html")

@app.route("/recommend-ui", methods=["POST"])
@handle_errors
def recommend_ui():
    """UI-based recommendation endpoint"""
    city = flask_request.form.get("city")
    event_type = flask_request.form.get("event")
    style = flask_request.form.get("style", "classic")

    if not city or not event_type:
        return render_template("index.html", error="Please provide both city and event type")

    try:
        weather = get_weather(city)
        outfit = recommend_outfit(weather, {"event_type": event_type, "style": style})
        
        return render_template("index.html", 
                             outfit=outfit, 
                             event_type=event_type, 
                             weather=weather,
                             city=city)
    except Exception as e:
        logger.error(f"Error in recommend_ui: {str(e)}")
        return render_template("index.html", error=f"Error: {str(e)}")

# --- JSON API ---

@app.route("/recommend", methods=["POST"])
@handle_errors
def recommend():
    """Main recommendation API endpoint"""
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    city = data.get("city")
    event = data.get("event", {})
    
    if not city:
        return jsonify({"error": "City is required"}), 400
    
    if not event or not event.get("event_type"):
        return jsonify({"error": "Event type is required"}), 400

    try:
        # Get weather data
        weather = get_weather(city)
        logger.info(f"Weather data retrieved for {city}: {weather}")
        
        # Get outfit recommendations
        outfit = recommend_outfit(weather, event)
        logger.info(f"Outfit recommendations generated: {len(outfit)} items")
        
        # Return comprehensive response
        response = {
            "outfit": outfit,
            "weather": weather,
            "city": city,
            "event": event,
            "timestamp": datetime.now().isoformat(),
            "message": "Outfit recommendations generated successfully"
        }
        
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"Error in recommend endpoint: {str(e)}")
        return jsonify({"error": str(e)}), 400

@app.route("/alternative", methods=["POST"])
@handle_errors
def get_alternative():
    """Get alternative item for a specific type"""
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    item_type = data.get("type")
    event_type = data.get("event_type")
    style = data.get("style", "classic")
    
    if not item_type or not event_type:
        return jsonify({"error": "Item type and event type are required"}), 400

    try:
        # Get weather for the current session (you might want to store this in session)
        # For now, we'll use a default weather
        weather = {"temperature": 70, "condition": "clear"}
        
        # Get alternative item
        alternative = get_alternative_item(item_type, weather, event_type, style)
        
        if alternative:
            return jsonify([alternative])
        else:
            return jsonify({"error": "No alternative found"}), 404
            
    except Exception as e:
        logger.error(f"Error in alternative endpoint: {str(e)}")
        return jsonify({"error": str(e)}), 400

# --- Feedback Route ---

@app.route("/feedback", methods=["POST"])
@handle_errors
def save_feedback():
    """Save user feedback for outfit items"""
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    item_id = data.get("item_id")
    event_type = data.get("event_type")
    feedback = data.get("feedback")
    
    if not all([item_id, event_type, feedback]):
        return jsonify({"error": "Missing required fields: item_id, event_type, feedback"}), 400

    if feedback not in ['like', 'dislike']:
        return jsonify({"error": "Feedback must be 'like' or 'dislike'"}), 400

    timestamp = datetime.now().isoformat()

    try:
        # Ensure feedback.csv exists
        feedback_file = "feedback.csv"
        file_exists = os.path.exists(feedback_file)
        
        with open(feedback_file, "a", newline="") as f:
            writer = csv.writer(f)
            if not file_exists:
                # Write header if file doesn't exist
                writer.writerow(["item_id", "event_type", "feedback", "timestamp"])
            writer.writerow([item_id, event_type, feedback, timestamp])

        logger.info(f"Feedback saved: {item_id}, {event_type}, {feedback}")
        return jsonify({
            "message": "Feedback recorded successfully",
            "timestamp": timestamp
        })
        
    except Exception as e:
        logger.error(f"Error saving feedback: {str(e)}")
        return jsonify({"error": "Failed to save feedback"}), 500

# --- Analytics Routes ---

@app.route("/analytics", methods=["GET"])
@handle_errors
def get_analytics():
    """Get analytics data for portfolio showcase"""
    try:
        # Read feedback data
        feedback_data = []
        if os.path.exists("feedback.csv"):
            with open("feedback.csv", "r") as f:
                reader = csv.DictReader(f)
                feedback_data = list(reader)
        
        # Read wardrobe data
        wardrobe_data = []
        if os.path.exists("wardrobe.csv"):
            with open("wardrobe.csv", "r") as f:
                reader = csv.DictReader(f)
                wardrobe_data = list(reader)
        
        # Calculate analytics
        total_feedback = len(feedback_data)
        likes = len([f for f in feedback_data if f.get('feedback') == 'like'])
        dislikes = len([f for f in feedback_data if f.get('feedback') == 'dislike'])
        total_items = len(wardrobe_data)
        
        analytics = {
            "total_recommendations": total_feedback,
            "likes": likes,
            "dislikes": dislikes,
            "satisfaction_rate": round((likes / total_feedback * 100) if total_feedback > 0 else 0, 2),
            "total_items": total_items,
            "popular_events": {},
            "recent_feedback": feedback_data[-5:] if feedback_data else []
        }
        
        # Calculate popular events
        for feedback in feedback_data:
            event = feedback.get('event_type', 'unknown')
            analytics["popular_events"][event] = analytics["popular_events"].get(event, 0) + 1
        
        return jsonify(analytics)
        
    except Exception as e:
        logger.error(f"Error getting analytics: {str(e)}")
        return jsonify({"error": "Failed to get analytics"}), 500

# --- Health Check ---

@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    })

# --- Error Handlers ---

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

# --- Run Server ---

if __name__ == '__main__':
    print("🚀 AI Fashion Stylist Server Starting...")
    print("📍 Visit the application at http://127.0.0.1:5001/")
    print("🔧 API Documentation:")
    print("   POST /recommend - Get outfit recommendations")
    print("   POST /alternative - Get alternative items")
    print("   POST /feedback - Save user feedback")
    print("   GET /analytics - Get usage analytics")
    print("   GET /health - Health check")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5001)
