# Real-Time API Integration Setup Guide

This project now supports **real-time data** from multiple public APIs! 🚀

## Available APIs

### 1. **Weather Data** (OpenWeatherMap)
- **What it provides**: Real-time temperature, humidity, pressure
- **API Key**: Free tier available at [OpenWeatherMap](https://openweathermap.org/api)
- **Rate Limit**: 60 calls/minute (free tier)

### 2. **Stock Market Data** (Alpha Vantage)
- **What it provides**: Real-time stock prices for AAPL, GOOGL, MSFT, TSLA
- **API Key**: Free tier available at [Alpha Vantage](https://www.alphavantage.co/support/#api-key)
- **Rate Limit**: 5 calls/minute (free tier)

### 3. **News Data** (NewsAPI)
- **What it provides**: Count of trending news articles by category
- **API Key**: Free tier available at [NewsAPI](https://newsapi.org/)
- **Rate Limit**: 100 requests/day (free tier)

### 4. **Cryptocurrency Data** (CoinGecko)
- **What it provides**: Real-time Bitcoin, Ethereum prices
- **API Key**: **NOT REQUIRED** - Free public API!
- **Rate Limit**: 10-50 calls/minute (no key needed)

## Setup Instructions

### Step 1: Get API Keys (Optional)

The system works with **mock data** by default, but you can enable real APIs:

1. **Weather API** (OpenWeatherMap):
   - Sign up at: https://openweathermap.org/api
   - Get your free API key
   - Add to `.env`: `WEATHER_API_KEY=your_key_here`

2. **Stock API** (Alpha Vantage):
   - Sign up at: https://www.alphavantage.co/support/#api-key
   - Get your free API key
   - Add to `.env`: `ALPHA_VANTAGE_API_KEY=your_key_here`

3. **News API** (NewsAPI):
   - Sign up at: https://newsapi.org/
   - Get your free API key
   - Add to `.env`: `NEWS_API_KEY=your_key_here`

4. **Crypto API** (CoinGecko):
   - No API key needed! Works out of the box.

### Step 2: Create `.env` File

Create a `.env` file in the project root:

```env
# API Keys (optional - for real-time data)
WEATHER_API_KEY=your_openweathermap_key_here
ALPHA_VANTAGE_API_KEY=your_alphavantage_key_here
NEWS_API_KEY=your_newsapi_key_here

# Enable/Disable Real APIs (default: True)
USE_REAL_APIS=True

# Other settings
DATABASE_URL=sqlite:///etl_data.db
BATCH_SIZE=100
STREAMING_INTERVAL=5.0
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run with Real APIs

```bash
# Run ETL pipeline with real APIs
python run_etl.py --iterations 10

# Or disable APIs and use mock data
USE_REAL_APIS=False python run_etl.py
```

## How It Works

1. **API Rate Limiting**: The system automatically manages API rate limits
   - Weather: 1 call per 10 minutes
   - Stocks: 1 call per minute
   - News: 1 call per 5 minutes
   - Crypto: 1 call per minute

2. **Fallback Mechanism**: If an API fails or rate limit is hit, the system automatically falls back to mock data

3. **Mixed Data**: The pipeline intelligently mixes real API data with simulated sensor data to fill batches

## Data Sources in Dashboard

The dashboard now shows:
- **Data Sources Card**: Displays which APIs are providing data
- **Source Metadata**: Each record includes source information in metadata
- **Real-time Updates**: See live data from APIs updating in real-time

## Example Data Types

With real APIs enabled, you'll see:
- `temperature` - From OpenWeatherMap
- `stock_price` - From Alpha Vantage (AAPL, GOOGL, etc.)
- `news_count` - From NewsAPI
- `crypto_price` - From CoinGecko (Bitcoin, Ethereum)
- Plus simulated: `humidity`, `pressure`, `traffic`, `sales`

## Troubleshooting

### APIs Not Working?
- Check your API keys in `.env`
- Verify API keys are valid and not expired
- Check rate limits - free tiers have restrictions
- System will automatically use mock data as fallback

### Rate Limit Errors?
- The system has built-in rate limiting
- Increase `STREAMING_INTERVAL` in config to slow down API calls
- Free API tiers have strict limits

### No Data Showing?
- Make sure `USE_REAL_APIS=True` in `.env`
- Check that at least one API key is configured
- System will use mock data if all APIs fail

## Advanced Configuration

### Customize API Sources

Edit `etl/api_sources.py` to:
- Add more stock symbols
- Change cities for weather
- Add more cryptocurrencies
- Customize rate limits

### Add New APIs

1. Create a new class in `etl/api_sources.py`
2. Add it to `RealTimeAPIExtractor`
3. Update rate limits in `call_intervals`
4. Add API key to `config.py` and `.env`

## Benefits of Real-Time APIs

✅ **Live Data**: Real-world data instead of random numbers  
✅ **Portfolio Showcase**: Demonstrates API integration skills  
✅ **Production-Ready**: Shows error handling and rate limiting  
✅ **Scalable**: Easy to add more APIs  
✅ **Resilient**: Automatic fallback to mock data  

---

**Note**: The project works perfectly fine without API keys using mock data. API keys are optional but recommended for a complete portfolio demonstration!

