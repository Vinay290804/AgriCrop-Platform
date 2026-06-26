# AgriCrop

AgriCrop is a Flask + HTML/CSS/JavaScript MVP for geospatial crop disease and soil moisture intelligence. It includes a working API, a farmer-facing dashboard, disease image upload flow, soil moisture prediction form, GeoJSON farm registration, and a Leaflet hotspot map.

## Features

- Disease detection endpoint with a replaceable MobileNetV2 service interface
- Disease stage, infected leaf percentage, risk level, and treatment recommendations
- Soil moisture, evaporation, and irrigation prediction endpoint
- AI irrigation advisor with water volume, timing, and next-irrigation guidance
- Farm registration using GeoJSON `Point` coordinates
- Farmer-facing farm registration with village, mandal, district, and country fields
- Hotspot and nearby outbreak APIs
- Weighted disease heat zones and nearby outbreak alerts
- Weather-based 7-day disease risk forecasting
- Crop yield prediction demo endpoint
- Farm health score and predictive outbreak intelligence
- English, Telugu, and Hindi dashboard labels
- Farm Overview with crop checks, field status, alerts, and Chart.js water history
- Multi-crop smart crop management for paddy, cotton, maize, wheat, tomato, chilli, groundnut, sugarcane, mango, coconut, banana, papaya, turmeric, and sunflower
- Farm Health Score, Today's Tasks, Crop Calendar, field comparison, and emergency crop check action
- Leaflet map with severity-colored disease markers
- Farmer-friendly Water Advisory flow with simple watering advice
- Camera-first Crop Scan flow for mobile leaf photos
- Crop Disease Guide with symptoms, cause, pesticide/fungicide, dose, and schedule
- Ask AgriCrop assistant page for English, Telugu, and Hindi questions

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python backend\app.py
```

Open `http://127.0.0.1:5000`.

## API

```http
GET  /api/health
GET  /api/summary
GET  /api/farm
POST /api/farm/register
POST /api/disease/predict
POST /api/moisture/predict
GET  /api/hotspots
GET  /api/outbreaks/nearby?latitude=17.385&longitude=78.4867&radius_km=10
GET  /api/outbreaks/alert?latitude=17.385&longitude=78.4867&radius_km=3
GET  /api/outbreaks/predictive
GET  /api/health-score/farm-1
GET  /api/disease-guide
GET  /api/crop-library
POST /api/forecast/disease
POST /api/yield/predict
POST /api/assistant/ask
```

`/api/farm/register` accepts administrative location fields and generates a stable demo GeoJSON point internally:

```json
{
  "farm_name": "Demo Village Farm",
  "crop_type": "Rice",
  "area": 3.2,
  "village": "Hanamkonda",
  "mandal": "Hanamkonda",
  "district": "Warangal",
  "country": "India"
}
```

## MongoDB Geospatial Index

When replacing the in-memory store with MongoDB Atlas, create the farm index with:

```python
db.farms.create_index([("location", "2dsphere")])
```

## ML Replacement Points

- `backend/services/mobilenet_predictor.py` is the drop-in location for TensorFlow/Keras MobileNetV2 image inference.
- `backend/services/moisture_predictor.py` is the drop-in location for a serialized scikit-learn, XGBoost, or Random Forest regressor.
