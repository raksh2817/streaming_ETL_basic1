"""
Real-Time API Integration Module
Fetches live data from various public APIs
"""
import requests
import time
import json
from datetime import datetime
from typing import Dict, Any, Optional
import os
from dotenv import load_dotenv

load_dotenv()

class WeatherAPI:
    """OpenWeatherMap API integration"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('WEATHER_API_KEY', '')
        self.base_url = 'https://api.openweathermap.org/data/2.5/weather'
    
    def get_weather_data(self, city: str = 'New York') -> Dict[str, Any]:
        """Fetch current weather data for a city"""
        if not self.api_key:
            # Fallback to mock data if no API key
            return self._mock_weather_data(city)
        
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            return {
                'record_id': f"weather_{int(time.time() * 1000)}",
                'timestamp': datetime.now().isoformat(),
                'data_type': 'temperature',
                'value': data['main']['temp'],
                'metadata': json.dumps({
                    'source': 'openweathermap',
                    'city': city,
                    'humidity': data['main']['humidity'],
                    'pressure': data['main']['pressure'],
                    'description': data['weather'][0]['description']
                })
            }
        except Exception as e:
            # Fallback to mock data on error
            return self._mock_weather_data(city)
    
    def _mock_weather_data(self, city: str) -> Dict[str, Any]:
        """Mock weather data when API is unavailable"""
        import random
        return {
            'record_id': f"weather_{int(time.time() * 1000)}",
            'timestamp': datetime.now().isoformat(),
            'data_type': 'temperature',
            'value': round(random.uniform(15.0, 35.0), 2),
            'metadata': json.dumps({
                'source': 'mock_weather',
                'city': city,
                'note': 'Using mock data - add WEATHER_API_KEY to .env for real data'
            })
        }


class StockAPI:
    """Stock market data API integration"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ALPHA_VANTAGE_API_KEY', '')
        self.base_url = 'https://www.alphavantage.co/query'
    
    def get_stock_price(self, symbol: str = 'AAPL') -> Dict[str, Any]:
        """Fetch real-time stock price"""
        if not self.api_key:
            return self._mock_stock_data(symbol)
        
        try:
            params = {
                'function': 'GLOBAL_QUOTE',
                'symbol': symbol,
                'apikey': self.api_key
            }
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            if 'Global Quote' in data and data['Global Quote']:
                quote = data['Global Quote']
                price = float(quote.get('05. price', 0))
                
                return {
                    'record_id': f"stock_{symbol}_{int(time.time() * 1000)}",
                    'timestamp': datetime.now().isoformat(),
                    'data_type': 'stock_price',
                    'value': price,
                    'metadata': json.dumps({
                        'source': 'alphavantage',
                        'symbol': symbol,
                        'change': quote.get('09. change', '0'),
                        'change_percent': quote.get('10. change percent', '0%')
                    })
                }
            else:
                return self._mock_stock_data(symbol)
        except Exception as e:
            return self._mock_stock_data(symbol)
    
    def _mock_stock_data(self, symbol: str) -> Dict[str, Any]:
        """Mock stock data when API is unavailable"""
        import random
        base_price = 150.0 if symbol == 'AAPL' else 100.0
        return {
            'record_id': f"stock_{symbol}_{int(time.time() * 1000)}",
            'timestamp': datetime.now().isoformat(),
            'data_type': 'stock_price',
            'value': round(base_price + random.uniform(-5, 5), 2),
            'metadata': json.dumps({
                'source': 'mock_stock',
                'symbol': symbol,
                'note': 'Using mock data - add ALPHA_VANTAGE_API_KEY to .env for real data'
            })
        }


class NewsAPI:
    """News API integration for trending topics"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('NEWS_API_KEY', '')
        self.base_url = 'https://newsapi.org/v2/top-headlines'
    
    def get_news_count(self, category: str = 'technology') -> Dict[str, Any]:
        """Get count of news articles in a category"""
        if not self.api_key:
            return self._mock_news_data(category)
        
        try:
            params = {
                'category': category,
                'apiKey': self.api_key,
                'pageSize': 1  # Just get count
            }
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            total_results = data.get('totalResults', 0)
            
            return {
                'record_id': f"news_{category}_{int(time.time() * 1000)}",
                'timestamp': datetime.now().isoformat(),
                'data_type': 'news_count',
                'value': float(total_results),
                'metadata': json.dumps({
                    'source': 'newsapi',
                    'category': category,
                    'status': data.get('status', 'unknown')
                })
            }
        except Exception as e:
            return self._mock_news_data(category)
    
    def _mock_news_data(self, category: str) -> Dict[str, Any]:
        """Mock news data when API is unavailable"""
        import random
        return {
            'record_id': f"news_{category}_{int(time.time() * 1000)}",
            'timestamp': datetime.now().isoformat(),
            'data_type': 'news_count',
            'value': round(random.uniform(50, 500), 0),
            'metadata': json.dumps({
                'source': 'mock_news',
                'category': category,
                'note': 'Using mock data - add NEWS_API_KEY to .env for real data'
            })
        }


class CryptoAPI:
    """Cryptocurrency API integration"""
    
    def __init__(self):
        self.base_url = 'https://api.coingecko.com/api/v3/simple/price'
    
    def get_crypto_price(self, coin: str = 'bitcoin') -> Dict[str, Any]:
        """Fetch cryptocurrency price (CoinGecko - free, no API key needed)"""
        try:
            params = {
                'ids': coin,
                'vs_currencies': 'usd'
            }
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            if coin in data and 'usd' in data[coin]:
                price = data[coin]['usd']
                
                return {
                    'record_id': f"crypto_{coin}_{int(time.time() * 1000)}",
                    'timestamp': datetime.now().isoformat(),
                    'data_type': 'crypto_price',
                    'value': float(price),
                    'metadata': json.dumps({
                        'source': 'coingecko',
                        'coin': coin,
                        'currency': 'usd'
                    })
                }
            else:
                return self._mock_crypto_data(coin)
        except Exception as e:
            return self._mock_crypto_data(coin)
    
    def _mock_crypto_data(self, coin: str) -> Dict[str, Any]:
        """Mock crypto data when API is unavailable"""
        import random
        base_prices = {
            'bitcoin': 45000,
            'ethereum': 2500,
            'dogecoin': 0.1
        }
        base = base_prices.get(coin, 1000)
        return {
            'record_id': f"crypto_{coin}_{int(time.time() * 1000)}",
            'timestamp': datetime.now().isoformat(),
            'data_type': 'crypto_price',
            'value': round(base + random.uniform(-base*0.05, base*0.05), 2),
            'metadata': json.dumps({
                'source': 'mock_crypto',
                'coin': coin,
                'note': 'Using mock data - API may be rate limited'
            })
        }


class RealTimeAPIExtractor:
    """Main class to extract data from multiple real-time APIs"""
    
    def __init__(self, use_apis: bool = True):
        self.use_apis = use_apis
        self.weather_api = WeatherAPI()
        self.stock_api = StockAPI()
        self.news_api = NewsAPI()
        self.crypto_api = CryptoAPI()
        
        # API call tracking to avoid rate limits
        self.last_calls = {}
        self.call_intervals = {
            'weather': 600,  # 10 minutes
            'stock': 60,     # 1 minute
            'news': 300,     # 5 minutes
            'crypto': 60     # 1 minute
        }
    
    def can_call_api(self, api_type: str) -> bool:
        """Check if we can call API based on rate limits"""
        if not self.use_apis:
            return False
        
        now = time.time()
        last_call = self.last_calls.get(api_type, 0)
        interval = self.call_intervals.get(api_type, 60)
        
        return (now - last_call) >= interval
    
    def get_real_time_batch(self, batch_size: int = 10) -> list:
        """Get a batch of real-time data from various APIs"""
        records = []
        
        # Weather data
        if self.can_call_api('weather'):
            try:
                records.append(self.weather_api.get_weather_data('New York'))
                self.last_calls['weather'] = time.time()
            except:
                pass
        
        # Stock data (multiple symbols)
        stock_symbols = ['AAPL', 'GOOGL', 'MSFT', 'TSLA']
        for symbol in stock_symbols[:min(2, batch_size // 4)]:
            if self.can_call_api('stock'):
                try:
                    records.append(self.stock_api.get_stock_price(symbol))
                    self.last_calls['stock'] = time.time()
                    time.sleep(0.5)  # Rate limit protection
                except:
                    pass
        
        # News data
        if self.can_call_api('news') and len(records) < batch_size:
            try:
                records.append(self.news_api.get_news_count('technology'))
                self.last_calls['news'] = time.time()
            except:
                pass
        
        # Crypto data
        crypto_coins = ['bitcoin', 'ethereum']
        for coin in crypto_coins[:min(2, batch_size - len(records))]:
            if self.can_call_api('crypto'):
                try:
                    records.append(self.crypto_api.get_crypto_price(coin))
                    self.last_calls['crypto'] = time.time()
                    time.sleep(0.5)
                except:
                    pass
        
        # Fill remaining with mock data if needed
        while len(records) < batch_size:
            import random
            records.append({
                'record_id': f"sensor_{int(time.time() * 1000)}",
                'timestamp': datetime.now().isoformat(),
                'data_type': random.choice(['humidity', 'pressure', 'traffic']),
                'value': round(random.uniform(10, 100), 2),
                'metadata': json.dumps({'source': 'simulated'})
            })
        
        return records[:batch_size]

