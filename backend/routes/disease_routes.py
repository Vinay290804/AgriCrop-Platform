import os
from uuid import uuid4

from flask import Blueprint, current_app, jsonify, request

from services.mobilenet_predictor import predict_disease
from utils.data_store import db, insert, utc_now

disease_bp = Blueprint("disease", __name__, url_prefix="/api/disease")


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]


@disease_bp.post("/predict")
def predict():
    farm_id = request.form.get("farm_id", "farm-1")
    file = request.files.get("image")
    if not file or not allowed_file(file.filename):
        return jsonify({"error": "Upload a JPG, JPEG, or PNG leaf image."}), 400

    image_bytes = file.read()
    result = predict_disease(image_bytes)
    farm = next((item for item in db["farms"] if item["_id"] == farm_id), {})
    filename = f"{uuid4().hex}_{file.filename}"
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    with open(path, "wb") as output:
        output.write(image_bytes)

    report = insert(
        "disease_reports",
        {
            "farm_id": farm_id,
            "disease_name": result["disease"],
            "confidence": result["confidence"],
            "severity": result["severity"],
            "disease_stage": result["disease_stage"],
            "infected_leaf_percentage": result["infected_leaf_percentage"],
            "recommended_actions": result["recommended_actions"],
            "cause": result["cause"],
            "recommended_product": result["recommended_product"],
            "dose": result["dose"],
            "spray_schedule": result["spray_schedule"],
            "expected_recovery": result["expected_recovery"],
            "urgency": result["urgency"],
            "image_path": path,
            "created_at": utc_now(),
        },
    )
    return jsonify({**result, "crop_type": farm.get("crop_type", "Crop"), "report": report})
