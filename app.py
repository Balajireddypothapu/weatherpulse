"""
WeatherPulse — Real-Time Weather Dashboard
A Python-powered weather application with Flask backend, 
real-time forecasts, and interactive visualizations.
"""

from flask import Flask, render_template, jsonify, request
import random
import math
from datetime import datetime, timedelta

app = Flask(__name__)

# ─── Data State ──────────────────────────────────────────────────

SEARCH_HISTORY = ["Frisco", "Dallas", "London"]

# ─── Simulated Weather Data Engine ───────────────────────────────

CITIES = {
    "New York": {"lat": 40.71, "lon": -74.01, "tz": "EST"},
    "London": {"lat": 51.51, "lon": -0.13, "tz": "GMT"},
    "Tokyo": {"lat": 35.68, "lon": 139.69, "tz": "JST"},
    "Sydney": {"lat": -33.87, "lon": 151.21, "tz": "AEST"},
    "Paris": {"lat": 48.86, "lon": 2.35, "tz": "CET"},
    "Dubai": {"lat": 25.20, "lon": 55.27, "tz": "GST"},
    "San Francisco": {"lat": 37.77, "lon": -122.42, "tz": "PST"},
    "Toronto": {"lat": 43.65, "lon": -79.38, "tz": "EST"},
    "Mumbai": {"lat": 19.08, "lon": 72.88, "tz": "IST"},
    "Berlin": {"lat": 52.52, "lon": 13.41, "tz": "CET"},
    "Dallas": {"lat": 32.78, "lon": -96.80, "tz": "CST"},
    "Frisco": {"lat": 33.15, "lon": -96.82, "tz": "CST"},
}

CONDITIONS = [
    {"name": "Sunny", "icon": "☀️", "code": "clear"},
    {"name": "Partly Cloudy", "icon": "⛅", "code": "partly_cloudy"},
    {"name": "Cloudy", "icon": "☁️", "code": "cloudy"},
    {"name": "Rainy", "icon": "🌧️", "code": "rainy"},
    {"name": "Thunderstorm", "icon": "⛈️", "code": "thunderstorm"},
    {"name": "Snowy", "icon": "🌨️", "code": "snowy"},
    {"name": "Foggy", "icon": "🌫️", "code": "foggy"},
    {"name": "Windy", "icon": "💨", "code": "windy"},
]


def generate_weather(city_name):
    """Generate realistic weather data for a city."""
    seed = hash(city_name + datetime.now().strftime("%Y-%m-%d-%H"))
    random.seed(seed)
    
    city = CITIES.get(city_name, {"lat": 0, "lon": 0, "tz": "UTC"})
    lat = city["lat"]
    
    # Temperature based on latitude (tropical = warmer)
    base_temp = 25 - abs(lat) * 0.4
    temp = round(base_temp + random.uniform(-5, 8), 1)
    feels_like = round(temp + random.uniform(-3, 3), 1)
    
    condition = random.choice(CONDITIONS)
    
    return {
        "city": city_name,
        "temperature": temp,
        "feels_like": feels_like,
        "condition": condition["name"],
        "icon": condition["icon"],
        "code": condition["code"],
        "humidity": random.randint(30, 95),
        "wind_speed": round(random.uniform(2, 35), 1),
        "wind_direction": random.choice(["N", "NE", "E", "SE", "S", "SW", "W", "NW"]),
        "pressure": random.randint(995, 1030),
        "visibility": round(random.uniform(2, 15), 1),
        "uv_index": random.randint(0, 11),
        "dew_point": round(temp - random.uniform(3, 12), 1),
        "sunrise": "06:{}".format(random.randint(10, 50)),
        "sunset": "18:{}".format(random.randint(20, 55)),
        "timezone": city["tz"],
        "lat": city["lat"],
        "lon": city["lon"],
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def generate_forecast(city_name, days=7):
    """Generate multi-day forecast."""
    forecast = []
    seed = hash(city_name + "forecast")
    random.seed(seed)
    
    city = CITIES.get(city_name, {"lat": 0, "lon": 0, "tz": "UTC"})
    base_temp = 25 - abs(city["lat"]) * 0.4
    
    for i in range(days):
        date = datetime.now() + timedelta(days=i)
        condition = random.choice(CONDITIONS)
        high = round(base_temp + random.uniform(0, 10), 1)
        low = round(high - random.uniform(5, 12), 1)
        
        forecast.append({
            "date": date.strftime("%Y-%m-%d"),
            "day_name": date.strftime("%A"),
            "day_short": date.strftime("%a"),
            "high": high,
            "low": low,
            "condition": condition["name"],
            "icon": condition["icon"],
            "code": condition["code"],
            "humidity": random.randint(30, 90),
            "wind_speed": round(random.uniform(5, 30), 1),
            "rain_chance": random.randint(0, 100),
        })
    
    return forecast


def generate_hourly(city_name, hours=24):
    """Generate hourly forecast."""
    hourly = []
    seed = hash(city_name + "hourly" + datetime.now().strftime("%Y-%m-%d"))
    random.seed(seed)
    
    city = CITIES.get(city_name, {"lat": 0, "lon": 0, "tz": "UTC"})
    base_temp = 25 - abs(city["lat"]) * 0.4
    
    for i in range(hours):
        time = datetime.now() + timedelta(hours=i)
        # Temperature varies by time of day
        hour_factor = math.sin((time.hour - 6) * math.pi / 12) * 5
        temp = round(base_temp + hour_factor + random.uniform(-2, 2), 1)
        condition = random.choice(CONDITIONS[:4])  # Simpler conditions for hourly
        
        hourly.append({
            "time": time.strftime("%H:%M"),
            "hour": time.hour,
            "temperature": temp,
            "condition": condition["name"],
            "icon": condition["icon"],
            "humidity": random.randint(35, 85),
            "wind_speed": round(random.uniform(3, 20), 1),
        })
    
    return hourly


def generate_air_quality(city_name):
    """Generate air quality data."""
    seed = hash(city_name + "air" + datetime.now().strftime("%Y-%m-%d"))
    random.seed(seed)
    
    aqi = random.randint(15, 180)
    
    if aqi <= 50:
        level, color = "Good", "#4caf50"
    elif aqi <= 100:
        level, color = "Moderate", "#ff9800"
    elif aqi <= 150:
        level, color = "Unhealthy for Sensitive Groups", "#f44336"
    else:
        level, color = "Unhealthy", "#9c27b0"
    
    return {
        "aqi": aqi,
        "level": level,
        "color": color,
        "pm25": round(random.uniform(5, 60), 1),
        "pm10": round(random.uniform(10, 100), 1),
        "o3": round(random.uniform(20, 80), 1),
        "no2": round(random.uniform(5, 50), 1),
    }


# ─── Routes ──────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/history")
def get_history():
    return jsonify({"history": SEARCH_HISTORY})

@app.route("/api/history/clear", methods=["POST"])
def clear_history():
    SEARCH_HISTORY.clear()
    return jsonify({"success": True})


@app.route("/api/weather/<city>")
def get_weather(city):
    city = city.replace("-", " ").title()
    if city not in CITIES:
        return jsonify({"error": f"City '{city}' not found"}), 404
    
    # Add to history if not present
    if city in CITIES and city not in SEARCH_HISTORY:
        SEARCH_HISTORY.insert(0, city)
        if len(SEARCH_HISTORY) > 5:
            SEARCH_HISTORY.pop()
    
    return jsonify({
        "current": generate_weather(city),
        "forecast": generate_forecast(city),
        "hourly": generate_hourly(city),
        "air_quality": generate_air_quality(city),
    })


@app.route("/api/cities")
def get_cities():
    return jsonify({"cities": list(CITIES.keys())})


@app.route("/api/search")
def search_cities():
    query = request.args.get("q", "").lower()
    results = [c for c in CITIES.keys() if query in c.lower()]
    return jsonify({"results": results})


if __name__ == "__main__":
    app.run(debug=True, port=5001)
