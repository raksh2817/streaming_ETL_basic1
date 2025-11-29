"""
Configuration file for the ETL pipeline
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Database Configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///etl_data.db')

# Kafka Configuration (optional - for real streaming)
KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
KAFKA_TOPIC = os.getenv('KAFKA_TOPIC', 'streaming_data')

# Flask Configuration
FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))
FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

# ETL Configuration
BATCH_SIZE = int(os.getenv('BATCH_SIZE', 100))
STREAMING_INTERVAL = float(os.getenv('STREAMING_INTERVAL', 1.0))  # seconds
USE_REAL_APIS = os.getenv('USE_REAL_APIS', 'True').lower() == 'true'

# API Keys (optional - for real-time data)
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', '')  # OpenWeatherMap
ALPHA_VANTAGE_API_KEY = os.getenv('ALPHA_VANTAGE_API_KEY', '')  # Stock data
NEWS_API_KEY = os.getenv('NEWS_API_KEY', '')  # NewsAPI.org

