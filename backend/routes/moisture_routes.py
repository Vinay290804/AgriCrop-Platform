from flask import Blueprint, jsonify, request

from services.moisture_predictor import predict_moisture
from utils.data_store import insert, utc_now

moisture_bp = Blueprint("moisture", __name__, url_prefix="/api/moisture")


@moisture_bp.post("/predict")
def predict():
    payload = request.get_json(force=True)
    result = predict_moisture(payload)
    record = insert(
        "moisture_predictions",
        {
            "farm_id": payload.get("farm_id", "farm-1"),
            **result,
            "water_required_liters": result["advisor"]["water_required_liters"],
            "timestamp": utc_now(),
        },
    )
    return jsonify({**result, "prediction": record})
