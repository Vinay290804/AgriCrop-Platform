# AgriCrop Product Requirements

## Goal

Build an AI and GIS agriculture intelligence platform that helps farmers detect crop disease early, estimate soil moisture, and track regional disease outbreaks.

## Core Modules

- User management with farmer, officer, and admin roles
- Farm registration with village, mandal, district, country, crop type, and area
- Crop disease image prediction for healthy, early blight, late blight, powdery mildew, rust, leaf spot, and mosaic virus
- Disease stage detection with infected leaf percentage and treatment recommendations
- Farmer-facing crop scan flow with camera capture and treatment-first results
- Soil moisture prediction from temperature, humidity, rainfall, wind speed, and soil type
- AI irrigation advisor with liters required, watering time window, and next-irrigation timing
- Farmer-facing Water Advisory language that avoids technical model terms
- Disease hotspot mapping through GeoJSON farm coordinates
- Weighted hotspot heat zones and nearby outbreak alerting
- Weather-based disease risk forecasting for the next 7 days
- Crop yield prediction from crop type, moisture, weather, and disease history
- Farm health score combining disease risk, water stress, and weather risk
- Predictive outbreak intelligence by district and disease
- Multilingual dashboard labels for English, Telugu, and Hindi
- Crop Disease Guide with symptoms, causes, prevention, spray, dose, and schedule
- Ask AgriCrop assistant for typed or browser-supported voice questions
- Multi-crop field portfolio for paddy, cotton, maize, wheat, tomato, chilli, groundnut, sugarcane, mango, coconut, banana, papaya, turmeric, and sunflower
- Crop-specific growth stage intelligence, today's tasks, crop calendar, and field comparison
- Smart alerts for disease, low moisture, and nearby outbreaks
- Analytics dashboard for reports, moisture history, and high-risk areas

## Non-Functional Targets

- Prediction response under 3 seconds once production models are loaded
- JWT authentication before production deployment
- Password hashing before production deployment
- MongoDB Atlas persistence with `2dsphere` farm indexes
- Designed to scale toward 50,000+ farms

## Current MVP Scope

The repository currently ships a working demo with in-memory data and deterministic predictor services. These services make the frontend and API testable immediately while keeping clean replacement points for trained ML models and MongoDB persistence.
