# AI Fashion Stylist 🎨👔

A sophisticated AI-powered fashion recommendation system that combines real-time weather data, machine learning algorithms, and user preferences to generate personalized outfit suggestions.

![AI Fashion Stylist](https://img.shields.io/badge/AI-Fashion%20Stylist-blue?style=for-the-badge&logo=python)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3+-red?style=for-the-badge&logo=flask)
![Weather API](https://img.shields.io/badge/Weather-API-orange?style=for-the-badge&logo=openweathermap)

## 🌟 Features

### 🎯 Core Functionality
- **Weather-Aware Recommendations**: Real-time weather integration for location-specific outfit suggestions
- **Event-Based Styling**: Context-aware recommendations for different occasions (casual, business, formal, date night, workout)
- **Style Preferences**: Personalized styling based on user preferences (minimalist, classic, bold, sporty, vintage)
- **Smart Scoring Algorithm**: Advanced ML-based scoring system considering multiple factors

### 🎨 User Experience
- **Modern UI/UX**: Sleek, responsive design with smooth animations
- **Real-Time Feedback**: Interactive like/dislike system for continuous learning
- **Alternative Suggestions**: Get different options for the same item type
- **Loading States**: Professional loading indicators and error handling
- **Mobile Responsive**: Optimized for all device sizes

### 🔧 Technical Excellence
- **RESTful API**: Clean, well-documented API endpoints
- **Error Handling**: Comprehensive error management and logging
- **Caching System**: Weather data caching for improved performance
- **Analytics Dashboard**: Usage statistics and insights
- **Health Monitoring**: Built-in health check endpoints

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenWeatherMap API key (free at [openweathermap.org](https://openweathermap.org/api))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-fashion-stylist.git
   cd ai-fashion-stylist
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   ```bash
   read -rs -p "OpenWeather API key: " OPENWEATHER_API_KEY
   export OPENWEATHER_API_KEY
   ```
   For deployments, set `OPENWEATHER_API_KEY` in the hosting provider’s secret settings. Never commit the key.

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   ```
   http://localhost:5000
   ```

## 📚 API Documentation

### Endpoints

#### `POST /recommend`
Get outfit recommendations based on weather and event context.

**Request Body:**
```json
{
  "city": "New York",
  "event": {
    "event_type": "business_meeting",
    "style": "classic"
  }
}
```

**Response:**
```json
{
  "outfit": [
    {
      "item_id": "001",
      "type": "jacket",
      "color": "black",
      "warmth": "high",
      "formality": "formal",
      "image": "001.jpg",
      "score": 8.5
    }
  ],
  "weather": {
    "temperature": 65,
    "condition": "clear",
    "city": "New York"
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### `POST /alternative`
Get alternative items for a specific clothing type.

#### `POST /feedback`
Save user feedback for outfit items.

#### `GET /analytics`
Get usage statistics and insights.

#### `GET /health`
Health check endpoint.

## 🧠 How It Works

### Recommendation Algorithm

The system uses a sophisticated scoring algorithm that considers multiple factors:

1. **Weather Appropriateness (30%)**
   - Temperature categorization (cold, cool, mild, warm, hot)
   - Weather condition matching (rain, snow, etc.)
   - Clothing warmth level optimization

2. **Style Preference (25%)**
   - Direct style tag matching
   - Style compatibility matrix
   - User preference weighting

3. **Formality Matching (25%)**
   - Event type to formality mapping
   - Context-appropriate clothing selection
   - Semi-formal event handling

4. **Popularity Score (20%)**
   - Community feedback integration
   - Like/dislike ratio consideration
   - Trending item recognition

### Weather Integration

- **Real-time API calls** to OpenWeatherMap
- **Intelligent caching** (5-minute cache duration)
- **Error handling** for network issues
- **Condition normalization** for consistent matching

### Data Management

- **CSV-based wardrobe** for easy maintenance
- **Feedback tracking** for continuous improvement
- **Analytics collection** for insights and optimization

## 🎨 UI/UX Features

### Design Principles
- **Modern Aesthetics**: Clean, minimalist design with gradient backgrounds
- **Responsive Layout**: Mobile-first approach with CSS Grid and Flexbox
- **Smooth Animations**: CSS transitions and keyframe animations
- **Accessibility**: Proper contrast ratios and keyboard navigation

### Interactive Elements
- **Hover Effects**: Card elevation and image scaling
- **Loading States**: Spinner animations and progress indicators
- **Feedback System**: Like/dislike buttons with visual feedback
- **Weather Display**: Dynamic weather information with icons

## 📊 Portfolio Highlights

### Technical Achievements
- **Full-Stack Development**: Complete web application with frontend and backend
- **API Integration**: Real-time weather data integration
- **Machine Learning**: Custom recommendation algorithm
- **Performance Optimization**: Caching and efficient data handling
- **Error Handling**: Comprehensive error management and logging

### Business Value
- **User Engagement**: Interactive feedback system for continuous learning
- **Personalization**: Context-aware recommendations
- **Scalability**: Modular architecture for easy expansion
- **Analytics**: Usage tracking and insights

### Code Quality
- **Clean Architecture**: Well-organized, maintainable code
- **Documentation**: Comprehensive docstrings and comments
- **Type Hints**: Python type annotations for better code clarity
- **Testing Ready**: Structured for easy unit testing

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Set Flask environment
export FLASK_ENV=development
export FLASK_DEBUG=1
```

### Customization
- **Wardrobe Data**: Edit `wardrobe.csv` to add/remove clothing items
- **Styling**: Modify CSS variables in `templates/index.html`
- **Algorithm**: Adjust scoring weights in `recommender.py`

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
```bash
# Using Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Using Docker
docker build -t ai-fashion-stylist .
docker run -p 5000:5000 ai-fashion-stylist
```

## 📈 Future Enhancements

### Planned Features
- **User Accounts**: Personalized wardrobe management
- **Image Recognition**: AI-powered clothing identification
- **Social Features**: Share outfits and get community feedback
- **Seasonal Trends**: Integration with fashion trend APIs
- **Shopping Integration**: Direct links to purchase recommended items

### Technical Improvements
- **Database Migration**: Move from CSV to PostgreSQL
- **Microservices**: Split into separate services
- **Machine Learning**: Implement more sophisticated ML models
- **Real-time Updates**: WebSocket integration for live updates

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Oscar Valles**
- Portfolio: [your-portfolio-url]
- LinkedIn: [your-linkedin]
- Email: [your-email]

## 🙏 Acknowledgments

- **OpenWeatherMap** for weather data API
- **Font Awesome** for beautiful icons
- **Google Fonts** for typography
- **Flask** community for the excellent web framework

---

⭐ **Star this repository if you found it helpful!**

---

*This project demonstrates advanced web development skills, AI/ML integration, and modern UI/UX design principles. Perfect for showcasing full-stack development capabilities in your portfolio.* 