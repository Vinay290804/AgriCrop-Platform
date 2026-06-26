from hashlib import sha256

from services.treatment_guide import get_treatment


DISEASE_CLASSES = [
    ("Healthy", "Low"),
    ("Early Blight", "Medium"),
    ("Late Blight", "High"),
    ("Powdery Mildew", "Medium"),
    ("Rust", "High"),
    ("Leaf Spot", "Medium"),
    ("Mosaic Virus", "High"),
]

TREATMENT_RECOMMENDATIONS = {
    "Healthy": [
        "Continue regular scouting every 3-4 days",
        "Maintain balanced irrigation and nutrition",
        "Keep leaf images as baseline health records",
    ],
    "Early Blight": [
        "Remove lower infected leaves",
        "Apply copper-based fungicide if spread increases",
        "Avoid overhead irrigation during evening hours",
    ],
    "Late Blight": [
        "Isolate infected plants immediately",
        "Apply recommended systemic fungicide",
        "Destroy severely infected foliage away from the field",
    ],
    "Powdery Mildew": [
        "Reduce canopy humidity through spacing and pruning",
        "Apply sulfur fungicide as advised locally",
        "Remove infected leaves and avoid excess nitrogen",
    ],
    "Rust": [
        "Remove heavily infected leaves",
        "Apply triazole fungicide according to crop guidance",
        "Improve airflow and monitor nearby fields",
    ],
    "Leaf Spot": [
        "Remove infected debris from the field",
        "Use protective fungicide before expected rainfall",
        "Rotate crops where recurring infection is observed",
    ],
    "Mosaic Virus": [
        "Remove infected plants to reduce spread",
        "Control aphids and whiteflies",
        "Use certified disease-free seed material next season",
    ],
}


def predict_disease(image_bytes):
    """Demo predictor. Replace this with a MobileNetV2 model load/inference path."""
    digest = sha256(image_bytes or b"agricrop").digest()
    index = digest[0] % len(DISEASE_CLASSES)
    disease, severity = DISEASE_CLASSES[index]
    confidence = round(82 + (digest[1] / 255) * 17, 2)
    infected_leaf_percentage = 0 if disease == "Healthy" else round(8 + (digest[2] / 255) * 78, 1)
    disease_stage = "Healthy"
    if infected_leaf_percentage >= 60:
        disease_stage = "Severe"
        severity = "High"
    elif infected_leaf_percentage >= 30:
        disease_stage = "Moderate"
        severity = "Medium"
    elif infected_leaf_percentage > 0:
        disease_stage = "Early"
        severity = "Low" if severity != "High" else "Medium"

    treatment = get_treatment(disease)
    return {
        "disease": disease,
        "confidence": confidence,
        "severity": severity,
        "disease_stage": disease_stage,
        "infected_leaf_percentage": infected_leaf_percentage,
        "risk_level": severity,
        "recommended_actions": treatment["actions"],
        "cause": treatment["cause"],
        "recommended_product": treatment["product"],
        "dose": treatment["dose"],
        "spray_schedule": treatment["schedule"],
        "expected_recovery": treatment["recovery"],
        "urgency": treatment["urgency"],
    }
