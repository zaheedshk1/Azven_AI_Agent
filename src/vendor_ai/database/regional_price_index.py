from typing import Dict

class RegionalPriceIndex:
    # Multipliers for base prices based on city
    INDEX = {
        "MUMBAI": 1.25,      # High real estate, high labor
        "BANGALORE": 1.15,
        "DELHI": 1.20,
        "PUNE": 1.10,
        "HYDERABAD": 1.12,
        "CHENNAI": 1.08,
        "DEFAULT": 1.0
    }

    @classmethod
    def get_multiplier(cls, city: str) -> float:
        return cls.INDEX.get(city.upper(), cls.INDEX["DEFAULT"])
