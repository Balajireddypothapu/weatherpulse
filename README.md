# 🌤️ WeatherPulse — Real-Time Weather Dashboard

A Python-powered weather dashboard with real-time forecasts, air quality monitoring, and interactive visualizations.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

## ✨ Features

- **Current Weather** — Temperature, humidity, wind, pressure, UV index
- **7-Day Forecast** — Daily high/low with weather icons and rain probability
- **Hourly Forecast** — 24-hour scrollable timeline with temperature curves
- **Air Quality Index** — PM2.5, PM10, O₃, NO₂ with color-coded AQI bar
- **12 Global Cities** — New York, London, Tokyo, Dubai, Frisco, and more
- **City Search** — Quick search with autocomplete
- **Responsive Design** — Works on desktop and mobile
- **Dark Theme** — Premium dark UI with cyan accents

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python, Flask |
| **Frontend** | HTML, CSS, JavaScript |
| **Data Engine** | Custom weather simulation algorithms |
| **Design** | Dark theme, responsive grid layout |

## 🚀 Getting Started

```bash
# Clone the repo
git clone https://github.com/Balajireddypothapu/weatherpulse.git
cd weatherpulse

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

Open **http://localhost:5001** in your browser.

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/cities` | List all available cities |
| `GET` | `/api/weather/<city>` | Full weather data (current, forecast, hourly, AQI) |
| `GET` | `/api/search?q=<query>` | Search cities by name |

## 📸 Screenshots

> Screenshots will be added after deployment.

## 📜 License

MIT License
