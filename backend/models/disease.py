from dataclasses import dataclass


@dataclass
class DiseaseReport:
    farm_id: str
    disease_name: str
    confidence: float
    severity: str
    image_path: str = ""

