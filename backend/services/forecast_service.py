from datetime import datetime, timedelta, timezone


def weather_disease_forecast(payload):
    temperature = float(payload.get("temperature", 29))
    humidity = float(payload.get("humidity", 72))
    rainfall = float(payload.get("rainfall", 6))
    wind_speed = float(payload.get("wind_speed", 8))
    crop_type = str(payload.get("crop_type", "Tomato")).title()

    base = humidity * 0.42 + rainfall * 2.2 - wind_speed * 0.7
    if 22 <= temperature <= 30:
        base += 16
    if crop_type in {"Tomato", "Potato", "Chili"}:
        base += 6

    forecast = []
    for day in range(7):
        rain_factor = rainfall * (1 + (day % 3) * 0.14)
        probability = max(5, min(96, round(base + rain_factor + day * 2.4)))
        forecast.append(
            {
                "date": (datetime.now(timezone.utc) + timedelta(days=day)).date().isoformat(),
                "label": "Today" if day == 0 else f"Day {day + 1}",
                "probability": probability,
                "risk_level": "High" if probability >= 70 else "Medium" if probability >= 40 else "Low",
                "likely_disease": likely_disease(crop_type, probability),
            }
        )
    return {"forecast": forecast}


def likely_disease(crop_type, probability):
    if crop_type in {"Tomato", "Potato"}:
        return "Late Blight" if probability >= 70 else "Early Blight"
    if crop_type == "Rice":
        return "Leaf Spot"
    if crop_type == "Cotton":
        return "Rust"
    return "Powdery Mildew" if probability >= 60 else "Leaf Spot"


def yield_prediction(payload):
    crop_type = str(payload.get("crop_type", "Tomato")).lower()
    soil_moisture = float(payload.get("soil_moisture", 52))
    disease_count = float(payload.get("disease_count", 1))
    rainfall = float(payload.get("rainfall", 8))

    base_yields = {
        "tomato": 48,
        "potato": 31,
        "rice": 4.8,
        "wheat": 3.7,
        "cotton": 2.2,
        "maize": 6.1,
        "chili": 2.8,
        "chilli": 2.8,
    }
    base = base_yields.get(crop_type, 4.0)
    moisture_factor = 1 - min(abs(60 - soil_moisture), 35) / 100
    disease_penalty = min(0.32, disease_count * 0.07)
    rainfall_bonus = min(0.12, rainfall / 250)
    expected = max(0.4, round(base * (moisture_factor - disease_penalty + rainfall_bonus), 2))
    unit = "Tons/Hectare"
    return {
        "expected_yield": expected,
        "unit": unit,
        "confidence": 78,
        "drivers": ["soil moisture", "disease history", "rainfall", "crop type"],
    }

