from flask import Blueprint, jsonify, request

from models.farm import Farm
from services.location_service import resolve_location
from utils.data_store import db, insert

farm_bp = Blueprint("farms", __name__, url_prefix="/api/farm")


@farm_bp.get("")
def list_farms():
    return jsonify({"farms": db["farms"]})


@farm_bp.post("/register")
def register_farm():
    payload = request.get_json(force=True)
    required = ["farm_name", "crop_type", "area", "mandal", "village", "district", "country"]
    missing = [field for field in required if payload.get(field) in (None, "")]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    latitude, longitude = resolve_location(
        mandal=payload["mandal"],
        village=payload["village"],
        district=payload["district"],
        country=payload["country"],
    )
    farm = Farm(
        user_id=payload.get("user_id", "user-demo"),
        farm_name=payload["farm_name"],
        crop_type=payload["crop_type"],
        area=float(payload["area"]),
        mandal=payload["mandal"],
        village=payload["village"],
        district=payload["district"],
        country=payload["country"],
        latitude=latitude,
        longitude=longitude,
    )
    return jsonify({"farm": insert("farms", farm.to_record())}), 201
