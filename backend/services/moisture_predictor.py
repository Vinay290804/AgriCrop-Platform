from services.crop_service import crop_profile

SOIL_FACTORS = {
    "sandy": -9,
    "loamy": 3,
    "clay": 8,
    "black": 6,
    "red": -2,
}


def predict_moisture(payload):
    temperature = float(payload.get("temperature", 30))
    humidity = float(payload.get("humidity", 60))
    rainfall = float(payload.get("rainfall", 0))
    wind_speed = float(payload.get("wind_speed", 8))
    soil_type = str(payload.get("soil_type", "loamy")).lower()

    moisture = 0.48 * humidity + 1.35 * rainfall - 0.62 * temperature - 0.8 * wind_speed
    moisture += SOIL_FACTORS.get(soil_type, 0) + 35
    soil_moisture = max(5, min(95, round(moisture)))
    evaporation_rate = max(2, min(40, round((temperature * 0.55) + (wind_speed * 0.9) - (humidity * 0.12))))
    irrigation = "Required" if soil_moisture < 45 else "Monitor" if soil_moisture < 60 else "Not Required"

    water_required_liters = calculate_water_required(
        soil_moisture=soil_moisture,
        area=float(payload.get("area", 1.0) or 1.0),
        crop_type=payload.get("crop_type", "Tomato"),
    )
    crop_guidance = crop_profile(payload.get("crop_type", "Tomato"))

    return {
        "soil_moisture": soil_moisture,
        "evaporation_rate": evaporation_rate,
        "irrigation": irrigation,
        "advisor": {
            "water_required_liters": water_required_liters,
            "recommended_time": "6:00 AM - 7:00 AM",
            "next_irrigation": "After 2 days" if irrigation == "Monitor" else "Today" if irrigation == "Required" else "After 4 days",
            "water_saving_tip": "Use drip irrigation and avoid watering during high wind periods.",
            "crop_specific_advice": crop_guidance["water_advice"],
            "growth_stage": crop_guidance["current_stage"],
            "nutrient_need": crop_guidance["nutrient_need"],
        },
    }


def calculate_water_required(soil_moisture, area, crop_type):
    crop_factor = {
        "tomato": 1.0,
        "potato": 0.95,
        "rice": 1.45,
        "wheat": 0.82,
        "cotton": 1.1,
        "maize": 1.05,
        "chili": 0.9,
        "chilli": 0.9,
    }.get(str(crop_type).lower(), 1.0)
    deficit = max(0, 65 - soil_moisture)
    return round(deficit * area * crop_factor * 18)
