from flask import Blueprint, jsonify, request

from services.crop_service import crop_library, field_advice
from services.forecast_service import weather_disease_forecast, yield_prediction
from services.geospatial_service import (
    farm_health_score,
    heatmap_points,
    hotspots,
    nearby_outbreaks,
    outbreak_alert,
    predictive_outbreaks,
)
from utils.data_store import db
from services.treatment_guide import answer_farmer_question, diseases_by_crop

analytics_bp = Blueprint("analytics", __name__, url_prefix="/api")


@analytics_bp.get("/summary")
def summary():
    high_risk = [report for report in db["disease_reports"] if report["severity"] == "High"]
    latest_moisture = db["moisture_predictions"][-1] if db["moisture_predictions"] else {}
    health_scores = [
        farm_health_score(farm["_id"], db["moisture_predictions"], db["disease_reports"]) for farm in db["farms"]
    ]
    scores_by_farm = {item["farm_id"]: item for item in health_scores}
    field_advice_items = [field_advice(farm, scores_by_farm[farm["_id"]]) for farm in db["farms"]]
    today_tasks = []
    crop_calendar = []
    for item in field_advice_items:
        today_tasks.extend([f"{item['field_name']}: {task}" for task in item["today_tasks"][:2]])
        crop_calendar.extend([{"field_name": item["field_name"], "task": task} for task in item["calendar"][:2]])
    return jsonify(
        {
            "total_farms": len(db["farms"]),
            "active_diseases": len(db["disease_reports"]),
            "high_risk_areas": len(high_risk),
            "moisture_status": latest_moisture.get("irrigation", "No data"),
            "farm_health_scores": health_scores,
            "field_advice": field_advice_items,
            "today_tasks": today_tasks[:6],
            "crop_calendar": crop_calendar[:8],
            "average_health_score": round(sum(item["overall_score"] for item in health_scores) / max(len(health_scores), 1)),
            "predictive_outbreaks": predictive_outbreaks(),
            "alerts": db["alerts"],
            "reports": db["disease_reports"],
            "moisture_predictions": db["moisture_predictions"],
        }
    )


@analytics_bp.get("/hotspots")
def disease_hotspots():
    return jsonify({"hotspots": hotspots(), "heatmap_points": heatmap_points()})


@analytics_bp.get("/outbreaks/nearby")
def outbreaks_nearby():
    latitude = request.args.get("latitude", 17.3850)
    longitude = request.args.get("longitude", 78.4867)
    radius = request.args.get("radius_km", 10)
    return jsonify({"outbreaks": nearby_outbreaks(latitude, longitude, radius)})


@analytics_bp.get("/outbreaks/alert")
def outbreaks_alert():
    latitude = request.args.get("latitude", 17.3850)
    longitude = request.args.get("longitude", 78.4867)
    radius = request.args.get("radius_km", 3)
    return jsonify(outbreak_alert(latitude, longitude, radius))


@analytics_bp.post("/forecast/disease")
def forecast_disease():
    return jsonify(weather_disease_forecast(request.get_json(force=True)))


@analytics_bp.post("/yield/predict")
def predict_yield():
    return jsonify(yield_prediction(request.get_json(force=True)))


@analytics_bp.get("/health-score/<farm_id>")
def health_score(farm_id):
    return jsonify(farm_health_score(farm_id, db["moisture_predictions"], db["disease_reports"]))


@analytics_bp.get("/outbreaks/predictive")
def predictive_outbreak_intelligence():
    return jsonify({"predictions": predictive_outbreaks()})


@analytics_bp.get("/disease-guide")
def disease_guide():
    return jsonify({"crops": diseases_by_crop()})


@analytics_bp.get("/crop-library")
def crops_library():
    return jsonify({"crops": crop_library()})


@analytics_bp.post("/assistant/ask")
def ask_assistant():
    payload = request.get_json(force=True)
    return jsonify(answer_farmer_question(payload.get("question", ""), payload.get("language", "en")))
