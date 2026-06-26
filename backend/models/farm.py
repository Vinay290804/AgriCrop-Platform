from dataclasses import dataclass


@dataclass
class Farm:
    user_id: str
    farm_name: str
    crop_type: str
    area: float
    mandal: str
    village: str
    district: str
    country: str
    latitude: float
    longitude: float

    def to_record(self):
        return {
            "user_id": self.user_id,
            "farm_name": self.farm_name,
            "crop_type": self.crop_type,
            "area": self.area,
            "mandal": self.mandal,
            "village": self.village,
            "district": self.district,
            "country": self.country,
            "location": {
                "type": "Point",
                "coordinates": [self.longitude, self.latitude],
            },
        }
