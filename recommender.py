import pandas as pd
import numpy as np
from typing import Dict, List, Optional
import logging

# Configure logging
logger = logging.getLogger(__name__)

# Load and clean wardrobe data
try:
    wardrobe = pd.read_csv('wardrobe.csv')
    wardrobe['type'] = wardrobe['type'].astype(str).str.strip()
    wardrobe['formality'] = wardrobe['formality'].astype(str).str.strip()
    wardrobe['warmth'] = wardrobe['warmth'].astype(str).str.strip()
    wardrobe['image'] = wardrobe['image'].astype(str).str.strip()
    wardrobe['style_tags'] = wardrobe['style_tags'].astype(str).str.strip()
    wardrobe['likes'] = wardrobe['likes'].fillna(0)
    logger.info(f"Wardrobe data loaded successfully with {len(wardrobe)} items")
except Exception as e:
    logger.error(f"Error loading wardrobe data: {e}")
    wardrobe = pd.DataFrame()

class FashionRecommender:
    """Advanced fashion recommendation system"""
    
    def __init__(self, wardrobe_data: pd.DataFrame):
        self.wardrobe = wardrobe_data
        self.temperature_ranges = {
            'cold': (0, 50),
            'cool': (50, 65),
            'mild': (65, 75),
            'warm': (75, 85),
            'hot': (85, 100)
        }
        
    def get_temperature_category(self, temp: float) -> str:
        """Categorize temperature for better recommendations"""
        for category, (min_temp, max_temp) in self.temperature_ranges.items():
            if min_temp <= temp <= max_temp:
                return category
        return 'mild'  # default
    
    def calculate_weather_score(self, item: pd.Series, weather: Dict) -> float:
        """Calculate weather appropriateness score"""
        temp = weather['temperature']
        condition = weather['condition']
        score = 0.0
        
        # Temperature scoring
        temp_category = self.get_temperature_category(temp)
        item_warmth = item['warmth'].lower()
        
        if temp_category == 'cold' and item_warmth in ['high', 'medium']:
            score += 3.0
        elif temp_category == 'cool' and item_warmth in ['high', 'medium']:
            score += 2.0
        elif temp_category == 'mild':
            score += 1.5
        elif temp_category == 'warm' and item_warmth in ['low', 'none']:
            score += 2.0
        elif temp_category == 'hot' and item_warmth in ['low', 'none']:
            score += 3.0
        
        # Weather condition scoring
        if condition == 'rainy' and item['type'] == 'umbrella':
            score += 5.0
        elif condition == 'rainy' and 'waterproof' in item.get('style_tags', '').lower():
            score += 2.0
        elif condition == 'snow' and item_warmth in ['high']:
            score += 2.0
            
        return score
    
    def calculate_style_score(self, item: pd.Series, style: str) -> float:
        """Calculate style preference score"""
        if not style:
            return 0.0
            
        style = style.lower()
        item_style_tags = item.get('style_tags', '').lower()
        
        # Direct style match
        if style in item_style_tags:
            return 3.0
        
        # Style compatibility matrix
        style_compatibility = {
            'minimalist': ['classic', 'neutral'],
            'classic': ['minimalist', 'vintage'],
            'bold': ['vintage', 'sporty'],
            'sporty': ['bold', 'casual'],
            'vintage': ['classic', 'bold']
        }
        
        if style in style_compatibility:
            for compatible_style in style_compatibility[style]:
                if compatible_style in item_style_tags:
                    return 1.5
        
        return 0.0
    
    def calculate_formality_score(self, item: pd.Series, event_type: str) -> float:
        """Calculate formality appropriateness score"""
        event_formality_map = {
            'casual_hangout': 'casual',
            'business_meeting': 'formal',
            'formal_event': 'formal',
            'date_night': 'semi-formal',
            'workout': 'casual'
        }
        
        required_formality = event_formality_map.get(event_type, 'casual')
        item_formality = item['formality'].lower()
        
        if item_formality == required_formality:
            return 3.0
        elif item_formality == 'any':
            return 2.0
        elif required_formality == 'semi-formal' and item_formality in ['casual', 'formal']:
            return 1.5
        
        return 0.0
    
    def calculate_popularity_score(self, item: pd.Series) -> float:
        """Calculate popularity score based on likes"""
        likes = item['likes']
        max_likes = self.wardrobe['likes'].max()
        
        if max_likes > 0:
            return (likes / max_likes) * 2.0
        return 0.0
    
    def get_smart_score(self, item: pd.Series, weather: Dict, event_type: str, style: str) -> float:
        """Calculate comprehensive smart score for item recommendation"""
        base_score = 0.0
        
        # Weather appropriateness (30% weight)
        weather_score = self.calculate_weather_score(item, weather)
        base_score += weather_score * 0.3
        
        # Style preference (25% weight)
        style_score = self.calculate_style_score(item, style)
        base_score += style_score * 0.25
        
        # Formality appropriateness (25% weight)
        formality_score = self.calculate_formality_score(item, event_type)
        base_score += formality_score * 0.25
        
        # Popularity (20% weight)
        popularity_score = self.calculate_popularity_score(item)
        base_score += popularity_score * 0.2
        
        # Add some randomness to avoid always recommending the same items
        random_factor = np.random.uniform(0.8, 1.2)
        
        return base_score * random_factor

# Initialize recommender
recommender = FashionRecommender(wardrobe)

def recommend_outfit(weather: Dict, event: Dict) -> List[Dict]:
    """
    Generate outfit recommendations based on weather and event context
    
    Args:
        weather: Dict containing temperature and condition
        event: Dict containing event_type and optional style
    
    Returns:
        List of recommended outfit items
    """
    if wardrobe.empty:
        logger.error("Wardrobe data not available")
        return []
    
    temp = weather['temperature']
    event_type = event['event_type'].lower()
    style = event.get('style', 'classic').lower()
    
    logger.info(f"Generating recommendations for {event_type} in {temp}°F weather with {style} style")
    
    # Determine formality requirements
    if event_type in ['business_meeting', 'formal_event']:
        formality = 'formal'
    elif event_type == 'date_night':
        formality = 'semi-formal'
    else:
        formality = 'casual'
    
    # Filter by formality
    if formality == 'semi-formal':
        filtered = wardrobe[wardrobe['formality'].isin(['casual', 'formal', 'any'])]
    else:
        filtered = wardrobe[wardrobe['formality'].isin([formality, 'any'])]
    
    if filtered.empty:
        logger.warning(f"No items found for formality: {formality}")
        filtered = wardrobe  # Fallback to all items
    
    # Apply smart scoring
    filtered['score'] = filtered.apply(
        lambda row: recommender.get_smart_score(row, weather, event_type, style), 
        axis=1
    )
    
    # Sort by score and select top items
    outfit = filtered.sort_values(by='score', ascending=False).head(5)
    
    # Log recommendations
    logger.info(f"Generated {len(outfit)} recommendations")
    for _, item in outfit.iterrows():
        logger.debug(f"Recommended: {item['type']} ({item['color']}) - Score: {item['score']:.2f}")
    
    return outfit.to_dict(orient='records')

def get_alternative_item(item_type: str, weather: Dict, event_type: str, style: str) -> Optional[Dict]:
    """
    Get an alternative item for a specific type
    
    Args:
        item_type: Type of item to find alternative for
        weather: Current weather conditions
        event_type: Type of event
        style: Style preference
    
    Returns:
        Alternative item or None if not found
    """
    if wardrobe.empty:
        return None
    
    # Filter by item type (excluding the current item)
    same_type_items = wardrobe[wardrobe['type'] == item_type].copy()
    
    if same_type_items.empty:
        logger.warning(f"No items found of type: {item_type}")
        return None
    
    # Calculate scores for alternatives
    same_type_items['score'] = same_type_items.apply(
        lambda row: recommender.get_smart_score(row, weather, event_type, style), 
        axis=1
    )
    
    # Sort by score and get the best alternative
    best_alternative = same_type_items.sort_values(by='score', ascending=False).iloc[0]
    
    logger.info(f"Alternative for {item_type}: {best_alternative['type']} ({best_alternative['color']})")
    
    return best_alternative.to_dict()

def get_outfit_insights(outfit: List[Dict], weather: Dict, event_type: str) -> Dict:
    """
    Generate insights about the recommended outfit
    
    Args:
        outfit: List of outfit items
        weather: Weather conditions
        event_type: Event type
    
    Returns:
        Dictionary containing outfit insights
    """
    if not outfit:
        return {}
    
    insights = {
        'total_items': len(outfit),
        'temperature_appropriate': 0,
        'style_cohesive': True,
        'formality_match': True,
        'recommendations': []
    }
    
    temp = weather['temperature']
    temp_category = recommender.get_temperature_category(temp)
    
    for item in outfit:
        # Temperature appropriateness
        item_warmth = item['warmth'].lower()
        if temp_category in ['cold', 'cool'] and item_warmth in ['high', 'medium']:
            insights['temperature_appropriate'] += 1
        elif temp_category in ['warm', 'hot'] and item_warmth in ['low', 'none']:
            insights['temperature_appropriate'] += 1
        elif temp_category == 'mild':
            insights['temperature_appropriate'] += 1
    
    # Generate recommendations
    if insights['temperature_appropriate'] < len(outfit) * 0.8:
        insights['recommendations'].append("Consider adding warmer items for the current temperature")
    
    if weather['condition'] == 'rainy' and not any(item['type'] == 'umbrella' for item in outfit):
        insights['recommendations'].append("Don't forget an umbrella for the rainy weather!")
    
    return insights

# Backward compatibility
def get_smart_score(item, weather, event_type, style):
    """Legacy function for backward compatibility"""
    return recommender.get_smart_score(item, weather, event_type, style)
