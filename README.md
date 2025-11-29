# 🚀 Real-Time ETL Streaming Pipeline with Flask Dashboard

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-orange.svg)](https://www.sqlalchemy.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A production-ready **ETL (Extract, Transform, Load)** pipeline system that processes streaming data in real-time and provides an interactive web dashboard for monitoring and visualization. This project demonstrates end-to-end data engineering capabilities including data extraction, transformation, database operations, and real-time data visualization.

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Dashboard Preview](#-dashboard-preview)
- [Database Schema](#-database-schema)
- [API Endpoints](#-api-endpoints)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)

## 🎯 Overview

This project implements a complete data pipeline solution that:

- **Extracts** streaming data from various sources (simulated data generator, extensible to Kafka, RabbitMQ, etc.)
- **Transforms** raw data through cleaning, validation, and aggregation processes
- **Loads** processed data into a SQL database with optimized schema design
- **Visualizes** data through an interactive Flask dashboard with real-time updates

Perfect for demonstrating skills in **Data Engineering**, **Backend Development**, **Database Design**, and **Full-Stack Development**.

## ✨ Key Features

### 🔄 ETL Pipeline
- **Real-time API Integration**: Fetches live data from multiple APIs (Weather, Stocks, News, Crypto)
- **Real-time Data Streaming**: Continuous data extraction with configurable batch processing
- **Data Transformation**: Automatic data cleaning, validation, and normalization
- **Statistical Aggregation**: Real-time calculation of metrics (avg, min, max, count) by data type
- **Error Handling**: Robust error handling with pipeline status tracking and automatic fallback
- **Rate Limiting**: Built-in API rate limit management to prevent exceeding API quotas
- **Scalable Architecture**: Modular design allowing easy extension to production systems

### 📊 Interactive Dashboard
- **Real-time Monitoring**: Live pipeline status and performance metrics
- **Data Source Tracking**: See which APIs are providing data (Weather, Stocks, News, Crypto)
- **Interactive Charts**: Plotly-powered time series visualizations
- **Data Statistics**: Aggregated insights by data type and time period
- **Auto-refresh**: Automatic dashboard updates every 5 seconds
- **Responsive Design**: Modern, mobile-friendly UI with gradient styling

### 🗄️ Database Management
- **Optimized Schema**: Efficient database design with proper indexing
- **Multi-table Architecture**: Separate tables for records, statistics, and pipeline status
- **Database Agnostic**: Easy migration from SQLite to PostgreSQL/MySQL
- **Connection Pooling**: Efficient database connection management

## 🏗️ Architecture

```
┌─────────────────┐
│  Data Source    │  (Simulated/Kafka/RabbitMQ)
│   (Streaming)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   EXTRACT       │  ──► Raw Data Collection
│   Module        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   TRANSFORM     │  ──► Data Cleaning & Validation
│   Module        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     LOAD        │  ──► Database Storage
│   Module        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌─────────────────┐
│   SQL Database  │◄─────│  Flask API      │
│   (SQLite/      │      │  (REST Endpoints)│
│   PostgreSQL)   │      └────────┬────────┘
└─────────────────┘               │
                                  ▼
                         ┌─────────────────┐
                         │  Dashboard UI    │
                         │  (Interactive)   │
                         └─────────────────┘
```

## 🛠️ Tech Stack

### Backend
- **Python 3.8+** - Core programming language
- **SQLAlchemy 2.0** - Database ORM and connection management
- **Flask 3.0** - Lightweight web framework for API and dashboard
- **Pandas** - Data manipulation and analysis
- **Requests** - HTTP library for API integration

### Real-Time APIs
- **OpenWeatherMap** - Weather data (temperature, humidity, pressure)
- **Alpha Vantage** - Stock market data (AAPL, GOOGL, MSFT, TSLA)
- **NewsAPI** - News article counts by category
- **CoinGecko** - Cryptocurrency prices (Bitcoin, Ethereum) - **No API key required!**

### Frontend
- **HTML5/CSS3** - Modern, responsive dashboard design
- **JavaScript (ES6+)** - Interactive UI and API integration
- **Plotly.js** - Interactive data visualization library

### Database
- **SQLite** (default) - Lightweight, file-based database
- **PostgreSQL/MySQL** - Production-ready alternatives (easily configurable)

### DevOps & Tools
- **python-dotenv** - Environment variable management
- **Flask-CORS** - Cross-origin resource sharing support

## 📁 Project Structure

```
Streaming_pipelines/
├── etl/                          # ETL pipeline modules
│   ├── __init__.py
│   ├── extract.py                # Data extraction from streaming source
│   ├── transform.py              # Data transformation and validation
│   ├── load.py                   # Database loading operations
│   └── pipeline.py               # Main ETL orchestrator
├── database/                     # Database management
│   ├── __init__.py
│   ├── schema.sql                # SQL database schema
│   └── db_manager.py             # Database connection manager
├── dashboard/                    # Flask dashboard application
│   ├── __init__.py
│   ├── app.py                    # Flask application and API routes
│   └── templates/
│       └── dashboard.html        # Interactive dashboard UI
├── config.py                     # Configuration settings
├── requirements.txt              # Python dependencies
├── run_etl.py                    # ETL pipeline runner script
├── run_dashboard.py              # Dashboard server script
├── .gitignore                    # Git ignore rules
└── README.md                     # Project documentation
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/raksh2817/streaming_ETL_basic1.git
cd streaming_ETL_basic1
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment** (optional)
```bash
# Copy and edit .env file if needed
# Database will be auto-initialized on first run
```

## 🚀 Real-Time API Integration

This project now supports **real-time data** from multiple public APIs! 

### Supported APIs
- 🌤️ **Weather Data** (OpenWeatherMap) - Real-time temperature, humidity, pressure
- 📈 **Stock Market** (Alpha Vantage) - Live stock prices
- 📰 **News Data** (NewsAPI) - Trending news article counts
- 💰 **Cryptocurrency** (CoinGecko) - Bitcoin, Ethereum prices (no API key needed!)

### Quick Setup
1. Get free API keys (optional - works with mock data by default):
   - [OpenWeatherMap](https://openweathermap.org/api)
   - [Alpha Vantage](https://www.alphavantage.co/support/#api-key)
   - [NewsAPI](https://newsapi.org/)

2. Create `.env` file:
```env
WEATHER_API_KEY=your_key_here
ALPHA_VANTAGE_API_KEY=your_key_here
NEWS_API_KEY=your_key_here
USE_REAL_APIS=True
```

3. See [API_SETUP.md](API_SETUP.md) for detailed setup instructions.

**Note**: The system works perfectly without API keys using intelligent mock data with automatic fallback!

## 💻 Usage

### Running the ETL Pipeline

**Process a single batch:**
```bash
python run_etl.py --single-batch
```

**Run continuously:**
```bash
python run_etl.py
```

**Run with custom parameters:**
```bash
python run_etl.py --batch-size 50 --iterations 10
```

### Running the Dashboard

**Start the Flask server:**
```bash
python run_dashboard.py
```

**Access the dashboard:**
Open your browser and navigate to `http://localhost:5000`

### Running Both Services

**Terminal 1 - ETL Pipeline:**
```bash
python run_etl.py --iterations 20
```

**Terminal 2 - Dashboard:**
```bash
python run_dashboard.py
```

The dashboard will automatically refresh every 5 seconds to show new data.

## 📸 Dashboard Preview

The dashboard provides:

- **Pipeline Status Card**: Real-time status with records processed count
- **Data Statistics Panel**: Aggregated metrics by data type (temperature, humidity, pressure, sales, traffic)
- **Time Series Chart**: Interactive Plotly visualization showing data trends over 24 hours
- **Recent Records Table**: Latest 100 processed records with timestamps and values

> **Note**: Screenshots can be added here to showcase the dashboard UI

## 🗃️ Database Schema

### Tables

1. **`streaming_records`**
   - Stores individual streaming data records
   - Indexed on `timestamp` and `data_type` for optimized queries
   - Fields: `id`, `timestamp`, `record_id`, `data_type`, `value`, `metadata`

2. **`data_statistics`**
   - Aggregated statistics by date and data type
   - Automatically updated during ETL process
   - Fields: `date`, `data_type`, `total_records`, `avg_value`, `min_value`, `max_value`

3. **`pipeline_status`**
   - Tracks pipeline execution history
   - Records success/failure status and error messages
   - Fields: `status`, `records_processed`, `last_run`, `error_message`

## 🔌 API Endpoints

The Flask application provides the following REST API endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard page |
| `/api/pipeline/status` | GET | Get current pipeline status |
| `/api/data/recent` | GET | Get recent 100 records |
| `/api/data/statistics` | GET | Get aggregated statistics |
| `/api/data/by-type` | GET | Get data grouped by type (last hour) |
| `/api/data/timeseries` | GET | Get time series data for charts |

## ⚙️ Configuration

Edit `config.py` or create a `.env` file to customize:

```python
DATABASE_URL = 'sqlite:///etl_data.db'  # Database connection
BATCH_SIZE = 100                         # Records per batch
STREAMING_INTERVAL = 1.0                 # Seconds between batches
FLASK_HOST = '0.0.0.0'                   # Dashboard host
FLASK_PORT = 5000                        # Dashboard port
```

## 🔮 Future Enhancements

- [x] **Real-Time API Integration**: Weather, Stocks, News, Crypto APIs ✅
- [ ] **Real Streaming Integration**: Add Kafka/RabbitMQ consumer support
- [ ] **Authentication**: Add user authentication and authorization
- [ ] **Data Export**: CSV/JSON export functionality
- [ ] **Alerting System**: Email/Slack notifications for pipeline failures
- [ ] **Advanced Analytics**: Machine learning predictions and anomaly detection
- [ ] **Docker Support**: Containerize the application for easy deployment
- [ ] **CI/CD Pipeline**: Automated testing and deployment
- [ ] **Multi-tenant Support**: Support for multiple data sources simultaneously
- [ ] **Caching Layer**: Redis integration for improved performance
- [ ] **GraphQL API**: Alternative API interface

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Rakshith Srinath**
- GitHub: [@raksh2817](https://github.com/raksh2817)
- LinkedIn: [rakshith-s-170298](https://linkedin.com/in/rakshith-s-170298)
- Portfolio: [portfolio-rakshith-eta.vercel.app](https://portfolio-rakshith-eta.vercel.app/)

---

⭐ If you found this project helpful, please give it a star!
