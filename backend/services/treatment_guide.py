DISEASE_LIBRARY = {
    "Early Blight": {
        "crops": ["Tomato", "Potato"],
        "cause": "Fungal infection",
        "symptoms": ["Brown rings on older leaves", "Yellowing around spots", "Lower leaves drying first"],
        "prevention": ["Avoid overwatering", "Keep leaves dry", "Remove crop waste after harvest"],
        "actions": ["Remove infected leaves", "Improve air circulation", "Avoid evening watering"],
        "product": "Mancozeb 75% WP",
        "dose": "2.5 grams per liter",
        "schedule": "Spray every 7 days",
        "recovery": "10-14 days",
        "urgency": "Treat within 3 days",
    },
    "Leaf Spot": {
        "crops": ["Tomato", "Rice", "Chili", "Cotton"],
        "cause": "Bacterial or fungal infection",
        "symptoms": ["Small dark spots", "Yellow edge around spots", "Leaves dry when infection spreads"],
        "prevention": ["Keep field clean", "Use disease-free seed", "Avoid water on leaves"],
        "actions": ["Remove infected leaves", "Keep field clean", "Avoid splashing water on leaves"],
        "product": "Copper Oxychloride",
        "dose": "3 grams per liter",
        "schedule": "Spray every 10 days",
        "recovery": "10-15 days",
        "urgency": "Treat within 4 days",
    },
    "Powdery Mildew": {
        "crops": ["Tomato", "Chili", "Cotton", "Wheat"],
        "cause": "Fungal infection in humid weather",
        "symptoms": ["White powder on leaves", "Leaf curling", "Weak plant growth"],
        "prevention": ["Reduce humidity", "Maintain spacing", "Avoid excess nitrogen"],
        "actions": ["Reduce humidity", "Remove infected leaves", "Improve sunlight in canopy"],
        "product": "Wettable Sulfur",
        "dose": "2 grams per liter",
        "schedule": "Repeat after 7 days",
        "recovery": "7-12 days",
        "urgency": "Treat within 3 days",
    },
    "Rust": {
        "crops": ["Wheat", "Cotton", "Maize", "Chili"],
        "cause": "Fungal spores spread by wind",
        "symptoms": ["Orange or brown powder spots", "Yellowing leaves", "Weak stems"],
        "prevention": ["Monitor nearby farms", "Use resistant varieties", "Avoid dense planting"],
        "actions": ["Remove heavily infected leaves", "Check nearby crop rows", "Improve airflow"],
        "product": "Propiconazole 25% EC",
        "dose": "1 ml per liter",
        "schedule": "Spray every 10-14 days if needed",
        "recovery": "12-18 days",
        "urgency": "Treat within 2 days",
    },
    "Late Blight": {
        "crops": ["Tomato", "Potato"],
        "cause": "Fast-spreading fungal-like infection during cool wet weather",
        "symptoms": ["Water-soaked leaf patches", "Dark lesions", "Rapid leaf collapse"],
        "prevention": ["Avoid overhead watering", "Remove infected plants", "Watch after rain"],
        "actions": ["Remove infected plants", "Do not compost infected leaves", "Spray quickly after detection"],
        "product": "Metalaxyl + Mancozeb",
        "dose": "2 grams per liter",
        "schedule": "Spray every 7 days during high risk",
        "recovery": "14-21 days",
        "urgency": "Treat immediately",
    },
    "Mosaic Virus": {
        "crops": ["Tomato", "Chili", "Cotton"],
        "cause": "Virus spread by sucking pests",
        "symptoms": ["Mosaic pattern on leaves", "Leaf curling", "Stunted growth"],
        "prevention": ["Control aphids and whiteflies", "Use healthy seedlings", "Remove infected plants"],
        "actions": ["Remove infected plants", "Control sucking pests", "Clean tools after use"],
        "product": "Neem oil or recommended pest control spray",
        "dose": "3 ml per liter for neem oil",
        "schedule": "Spray every 7 days for pest control",
        "recovery": "Affected plants may not fully recover",
        "urgency": "Remove affected plants soon",
    },
    "Healthy": {
        "crops": ["Tomato", "Potato", "Rice", "Wheat", "Cotton", "Maize", "Chili"],
        "cause": "No visible disease detected",
        "symptoms": ["Normal leaf color", "No major spots", "Steady plant growth"],
        "prevention": ["Check crop twice a week", "Water in the morning", "Keep field clean"],
        "actions": ["Continue regular care", "Take another photo if symptoms appear"],
        "product": "No spray needed",
        "dose": "Not required",
        "schedule": "Check again after 3-4 days",
        "recovery": "Crop looks healthy",
        "urgency": "No urgent action",
    },
}


def get_treatment(disease):
    return DISEASE_LIBRARY.get(disease, DISEASE_LIBRARY["Leaf Spot"])


def diseases_by_crop():
    crops = {}
    for disease, details in DISEASE_LIBRARY.items():
        for crop in details["crops"]:
            crops.setdefault(crop, []).append({"name": disease, **details})
    return crops


def answer_farmer_question(question, language="en"):
    text = str(question).lower()
    if "yellow" in text or "spot" in text or "మచ్చ" in text or "पीले" in text:
        disease = "Early Blight"
    elif "white" in text or "powder" in text or "తెల్ల" in text or "सफेद" in text:
        disease = "Powdery Mildew"
    elif "orange" in text or "rust" in text:
        disease = "Rust"
    else:
        disease = "Leaf Spot"

    guide = get_treatment(disease)
    if language == "te":
        message = f"సంభావ్య వ్యాధి: {disease}. చికిత్స: {guide['product']}. మోతాదు: {guide['dose']}."
    elif language == "hi":
        message = f"संभावित रोग: {disease}. उपचार: {guide['product']}. मात्रा: {guide['dose']}."
    else:
        message = f"Possible disease: {disease}. Recommended treatment: {guide['product']}. Dose: {guide['dose']}."
    return {"possible_disease": disease, "message": message, "treatment": guide}

