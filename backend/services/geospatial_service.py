from math import asin, cos, radians, sin, sqrt

from utils.data_store import db


def distance_km(point_a, point_b):
    lon1, lat1 = point_a
    lon2, lat2 = point_b
    radius = 6371
    d_lat = radians(lat2 - lat1)
    d_lon = radians(lon2 - lon1)
    a = sin(d_lat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(d_lon / 2) ** 2
    return 2 * radius * asin(sqrt(a))


def hotspots():
    reports_by_farm = {report["farm_id"]: report for report in db["disease_reports"]}
    items = []
    for farm in db["farms"]:
        report = reports_by_farm.get(farm["_id"])
        if not report:
            continue
        items.append(
            {
                **farm,
                "disease_name": report["disease_name"],
                "confidence": report["confidence"],
                "severity": report["severity"],
            }
        )
    return items


def heatmap_points():
    weight_by_severity = {"High": 0.9, "Medium": 0.58, "Low": 0.28}
    return [
        [
            item["location"]["coordinates"][1],
            item["location"]["coordinates"][0],
            weight_by_severity.get(item["severity"], 0.3),
        ]
        for item in hotspots()
    ]


def nearby_outbreaks(latitude, longitude, radius_km=5):
    origin = [float(longitude), float(latitude)]
    nearby = []
    for item in hotspots():
        distance = distance_km(origin, item["location"]["coordinates"])
        if distance <= float(radius_km):
            nearby.append({**item, "distance_km": round(distance, 2)})
    return sorted(nearby, key=lambda item: item["distance_km"])


def outbreak_alert(latitude, longitude, radius_km=3):
    outbreaks = nearby_outbreaks(latitude, longitude, radius_km)
    if not outbreaks:
        return {
            "alert": False,
            "message": "No disease outbreak detected within the selected radius.",
            "outbreaks": [],
        }
    nearest = outbreaks[0]
    return {
        "alert": True,
        "message": f"{nearest['disease_name']} reported {nearest['distance_km']} km nearby. Check your crop immediately.",
        "outbreaks": outbreaks,
    }


def predictive_outbreaks():
    predictions = []
    for item in hotspots():
        probability = 74 if item["severity"] == "High" else 56 if item["severity"] == "Medium" else 31
        predictions.append(
            {
                "district": item.get("district") or "Unknown District",
                "disease": item["disease_name"],
                "probability": probability,
                "risk_level": "High" if probability >= 70 else "Medium" if probability >= 45 else "Low",
                "location": item["location"],
            }
        )
    return sorted(predictions, key=lambda item: item["probability"], reverse=True)


def farm_health_score(farm_id, moisture_predictions, disease_reports):
    farm_reports = [report for report in disease_reports if report["farm_id"] == farm_id]
    farm_moisture = [item for item in moisture_predictions if item["farm_id"] == farm_id]
    disease_risk = min(100, sum({"High": 32, "Medium": 20, "Low": 8}.get(report["severity"], 10) for report in farm_reports))
    latest_moisture = farm_moisture[-1]["soil_moisture"] if farm_moisture else 55
    water_stress = max(0, min(100, 65 - latest_moisture))
    weather_risk = 30 if disease_risk > 20 else 18
    overall = max(0, min(100, round(100 - disease_risk * 0.45 - water_stress * 0.35 - weather_risk * 0.2)))
    return {
        "farm_id": farm_id,
        "disease_risk": disease_risk,
        "water_stress": water_stress,
        "weather_risk": weather_risk,
        "overall_score": overall,
        "status": "Excellent" if overall >= 85 else "Good" if overall >= 70 else "At Risk",
    }
