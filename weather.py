import os
import requests
import time
import logging
from typing import Dict, Optional
from datetime import datetime, timedelta

# Configure logging
logger = logging.getLogger(__name__)

# API Configuration
API_KEY = os.getenv("OPENWEATHER_API_KEY", "").strip()
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
CACHE_DURATION = 300  # 5 minutes cache

# Simple in-memory cache
weather_cache = {}

class WeatherService:
    """Enhanced weather service with caching and error handling"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = BASE_URL
        
    def _is_cache_valid(self, city: str) -> bool:
        """Check if cached weather data is still valid"""
        if city not in weather_cache:
            return False
        
        cache_time = weather_cache[city]['timestamp']
        return datetime.now() - cache_time < timedelta(seconds=CACHE_DURATION)
    
    def _get_cached_weather(self, city: str) -> Optional[Dict]:
        """Get weather data from cache if valid"""
        if self._is_cache_valid(city):
            logger.info(f"Using cached weather data for {city}")
            return weather_cache[city]['data']
        return None
    
    def _cache_weather(self, city: str, weather_data: Dict):
        """Cache weather data with timestamp"""
        weather_cache[city] = {
            'data': weather_data,
            'timestamp': datetime.now()
        }
        logger.info(f"Weather data cached for {city}")
    
    def _normalize_condition(self, condition: str) -> str:
        """Normalize weather condition for better matching"""
        condition = condition.lower()
        
        # Map OpenWeather conditions to our simplified categories
        condition_mapping = {
            'clear': 'clear',
            'clouds': 'clouds',
            'rain': 'rain',
            'drizzle': 'rain',
            'thunderstorm': 'thunderstorm',
            'snow': 'snow',
            'mist': 'mist',
            'fog': 'fog',
            'haze': 'haze',
            'smoke': 'haze',
            'dust': 'haze',
            'sand': 'haze',
            'ash': 'haze',
            'squall': 'rain',
            'tornado': 'thunderstorm'
        }
        
        return condition_mapping.get(condition, 'clear')
    
    def get_weather(self, city: str) -> Dict:
        """
        Get weather data for a city with caching and error handling
        
        Args:
            city: City name to get weather for
            
        Returns:
            Dict containing temperature and weather condition
            
        Raises:
            Exception: If weather data cannot be retrieved
        """
        if not city:
            raise ValueError("City name is required")
        
        city = city.strip()
        if not city:
            raise ValueError("City name cannot be empty")
        
        if not self.api_key:
            raise RuntimeError("OPENWEATHER_API_KEY is not configured")

        # Check cache first
        cached_data = self._get_cached_weather(city)
        if cached_data:
            return cached_data
        
        try:
            logger.info(f"Fetching weather data for {city}")
            
            # Prepare request parameters
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'imperial',  # Use Fahrenheit
                'lang': 'en'
            }
            
            # Make API request with timeout
            response = requests.get(
                self.base_url, 
                params=params, 
                timeout=10
            )
            
            # Check response status
            if response.status_code == 200:
                data = response.json()
                
                # Extract weather information
                temperature = data['main']['temp']
                condition = data['weather'][0]['main']
                humidity = data['main'].get('humidity', 0)
                wind_speed = data['wind'].get('speed', 0)
                
                # Normalize condition
                normalized_condition = self._normalize_condition(condition)
                
                weather_data = {
                    "temperature": temperature,
                    "condition": normalized_condition,
                    "humidity": humidity,
                    "wind_speed": wind_speed,
                    "city": city,
                    "timestamp": datetime.now().isoformat()
                }
                
                # Cache the result
                self._cache_weather(city, weather_data)
                
                logger.info(f"Weather data retrieved for {city}: {temperature}°F, {normalized_condition}")
                return weather_data
                
            elif response.status_code == 404:
                raise Exception(f"City '{city}' not found. Please check the spelling.")
            elif response.status_code == 401:
                raise Exception("Invalid API key. Please check your OpenWeatherMap API key.")
            elif response.status_code == 429:
                raise Exception("API rate limit exceeded. Please try again later.")
            else:
                raise Exception(f"Weather API error: {response.status_code}")
                
        except requests.exceptions.Timeout:
            logger.error(f"Timeout while fetching weather for {city}")
            raise Exception("Weather service timeout. Please try again.")
        except requests.exceptions.ConnectionError:
            logger.error(f"Connection error while fetching weather for {city}")
            raise Exception("Unable to connect to weather service. Please check your internet connection.")
        except requests.exceptions.RequestException:
            logger.error(f"Request error while fetching weather for {city}")
            raise RuntimeError("Error fetching weather data") from None
        except KeyError as e:
            logger.error(f"Unexpected API response format for {city}: {e}")
            raise Exception("Unexpected weather data format received.")
        except Exception as e:
            logger.error(f"Unexpected error while fetching weather for {city}: {e}")
            raise Exception(f"An unexpected error occurred: {str(e)}")

# Initialize weather service
weather_service = WeatherService(API_KEY)

def get_weather(city: str) -> Dict:
    """
    Get weather data for a city
    
    Args:
        city: City name to get weather for
        
    Returns:
        Dict containing temperature and weather condition
    """
    return weather_service.get_weather(city)

def get_weather_summary(city: str) -> Dict:
    """
    Get a human-readable weather summary
    
    Args:
        city: City name
        
    Returns:
        Dict containing weather summary
    """
    try:
        weather = get_weather(city)
        
        temp = weather['temperature']
        condition = weather['condition']
        
        # Generate temperature description
        if temp < 32:
            temp_desc = "freezing"
        elif temp < 50:
            temp_desc = "cold"
        elif temp < 65:
            temp_desc = "cool"
        elif temp < 75:
            temp_desc = "mild"
        elif temp < 85:
            temp_desc = "warm"
        else:
            temp_desc = "hot"
        
        # Generate condition description
        condition_descriptions = {
            'clear': 'clear skies',
            'clouds': 'cloudy',
            'rain': 'rainy',
            'snow': 'snowy',
            'thunderstorm': 'stormy',
            'mist': 'misty',
            'fog': 'foggy',
            'haze': 'hazy'
        }
        
        condition_desc = condition_descriptions.get(condition, condition)
        
        summary = {
            "description": f"{temp_desc} and {condition_desc}",
            "temperature": f"{temp}°F",
            "condition": condition,
            "city": city,
            "recommendation": _get_weather_recommendation(temp, condition)
        }
        
        return summary
        
    except Exception as e:
        logger.error(f"Error generating weather summary for {city}: {e}")
        return {
            "description": "Weather information unavailable",
            "error": str(e)
        }

def _get_weather_recommendation(temp: float, condition: str) -> str:
    """Generate clothing recommendation based on weather"""
    if temp < 40:
        return "Bundle up! Wear warm layers and consider a heavy coat."
    elif temp < 60:
        return "Dress warmly with a jacket or sweater."
    elif temp < 75:
        return "Comfortable weather - light layers work well."
    elif temp < 85:
        return "Warm weather - light, breathable clothing recommended."
    else:
        return "Hot weather - wear light, loose-fitting clothing."
    
    if condition == 'rain':
        return "Don't forget rain protection!"
    elif condition == 'snow':
        return "Stay warm and dry with appropriate winter gear."

# Backward compatibility
def get_weather_simple(city: str) -> Dict:
    """Simple weather function for backward compatibility"""
    weather = get_weather(city)
    return {
        "temperature": weather["temperature"],
        "condition": weather["condition"]
    }

