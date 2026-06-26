from datetime import datetime, timezone
from uuid import uuid4


def utc_now():
    return datetime.now(timezone.utc).isoformat()


db = {
    "users": [
        {
            "_id": "user-demo",
            "name": "Demo Farmer",
            "email": "farmer@agricrop.local",
            "password": "demo123",
            "role": "Farmer",
        }
    ],
    "farms": [
        {
            "_id": "farm-1",
            "user_id": "user-demo",
            "farm_name": "Paddy Field",
            "crop_type": "Paddy",
            "area": 4.5,
            "mandal": "Charminar",
            "village": "Moghalpura",
            "district": "Hyderabad",
            "country": "India",
            "location": {"type": "Point", "coordinates": [78.4867, 17.3850]},
        },
        {
            "_id": "farm-2",
            "user_id": "user-demo",
            "farm_name": "Cotton Field",
            "crop_type": "Cotton",
            "area": 2.8,
            "mandal": "Moinabad",
            "village": "Aziz Nagar",
            "district": "Rangareddy",
            "country": "India",
            "location": {"type": "Point", "coordinates": [78.4011, 17.4933]},
        },
        {
            "_id": "farm-3",
            "user_id": "user-demo",
            "farm_name": "Mango Orchard",
            "crop_type": "Mango",
            "area": 2.0,
            "mandal": "Chevella",
            "village": "Kandawada",
            "district": "Rangareddy",
            "country": "India",
            "location": {"type": "Point", "coordinates": [78.1272, 17.3067]},
        },
        {
            "_id": "farm-4",
            "user_id": "user-demo",
            "farm_name": "Coconut Farm",
            "crop_type": "Coconut",
            "area": 3.0,
            "mandal": "Narsapur",
            "village": "Rustumbada",
            "district": "Medak",
            "country": "India",
            "location": {"type": "Point", "coordinates": [78.2608, 18.0453]},
        },
    ],
    "disease_reports": [
        {
            "_id": "report-1",
            "farm_id": "farm-1",
            "disease_name": "Early Blight",
            "confidence": 91.4,
            "severity": "Medium",
            "disease_stage": "Moderate",
            "infected_leaf_percentage": 35,
            "recommended_actions": ["Remove lower infected leaves", "Apply copper-based fungicide if spread increases"],
            "image_path": "",
            "created_at": utc_now(),
        },
        {
            "_id": "report-2",
            "farm_id": "farm-2",
            "disease_name": "Rust",
            "confidence": 96.2,
            "severity": "High",
            "disease_stage": "Severe",
            "infected_leaf_percentage": 68,
            "recommended_actions": ["Remove heavily infected leaves", "Apply triazole fungicide according to crop guidance"],
            "image_path": "",
            "created_at": utc_now(),
        },
    ],
    "moisture_predictions": [
        {
            "_id": "moisture-1",
            "farm_id": "farm-1",
            "soil_moisture": 43,
            "evaporation_rate": 11,
            "irrigation": "Required",
            "timestamp": utc_now(),
        }
    ],
    "alerts": [
        {
            "_id": "alert-1",
            "type": "Nearby outbreak",
            "message": "Rust cases reported within the monitoring area.",
            "severity": "High",
            "created_at": utc_now(),
        }
    ],
}


def insert(collection, item):
    record = {"_id": f"{collection[:-1]}-{uuid4().hex[:10]}", **item}
    db[collection].append(record)
    return record
