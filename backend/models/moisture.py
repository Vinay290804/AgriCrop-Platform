from dataclasses import dataclass


@dataclass
class MoisturePrediction:
    farm_id: str
    soil_moisture: int
    evaporation_rate: int
    irrigation: str

