def _normalize_location_name(location: str) -> str:
    """Normalize a village/town string so lookups work even with spaces or extra text."""
    if not location:
        return ""
    return "".join(ch for ch in location.strip().lower() if ch.isalnum())


def get_location_weather(location: str, district: str = "", state: str = "", country: str = ""):
    """Return estimated weather values (rainfall, temperature, humidity) for a location."""
    default_weather = {
        'rainfall': 900,
        'temperature': 26,
        'humidity': 65,
        'note': 'Weather values are estimated automatically from your location.'
    }

    if not location or not location.strip():
        default_weather['note'] = 'Enter your village or town to use location-based weather automatically.'
        return default_weather

    key = _normalize_location_name(location)
    weather_map = {
        'rampur': {'rainfall': 650, 'temperature': 28.5, 'humidity': 80, 'note': 'Using weather from Rampur village.'},
        'sukhdevpur': {'rainfall': 1200, 'temperature': 30.2, 'humidity': 82, 'note': 'Using weather from Sukhdevpur village.'},
        'bhimgarh': {'rainfall': 480, 'temperature': 22.1, 'humidity': 45, 'note': 'Using weather from Bhimgarh village.'},
        'kalanpur': {'rainfall': 580, 'temperature': 20.8, 'humidity': 55, 'note': 'Using weather from Kalanpur village.'},
        'madhopur': {'rainfall': 900, 'temperature': 29.5, 'humidity': 78, 'note': 'Using weather from Madhopur village.'},
        'haripur': {'rainfall': 750, 'temperature': 27.3, 'humidity': 75, 'note': 'Using weather from Haripur village.'},
        'bisarpur': {'rainfall': 420, 'temperature': 19.5, 'humidity': 40, 'note': 'Using weather from Bisarpur village.'},
        'bisolgarh': {'rainfall': 1100, 'temperature': 31.0, 'humidity': 85, 'note': 'Using weather from Bisolgarh village.'},
        'nagla': {'rainfall': 550, 'temperature': 21.7, 'humidity': 50, 'note': 'Using weather from Nagla village.'},
        'dhani': {'rainfall': 700, 'temperature': 26.8, 'humidity': 62, 'note': 'Using weather from Dhani village.'},
        'tandpur': {'rainfall': 680, 'temperature': 24.2, 'humidity': 70, 'note': 'Using weather from Tandpur village.'},
        'kadipur': {'rainfall': 850, 'temperature': 28.9, 'humidity': 70, 'note': 'Using weather from Kadipur village.'},
        'bundarpur': {'rainfall': 350, 'temperature': 18.5, 'humidity': 75, 'note': 'Using weather from Bundarpur village.'},
        'gopalpur': {'rainfall': 1000, 'temperature': 30.5, 'humidity': 78, 'note': 'Using weather from Gopalpur village.'},
        'dashrathgarh': {'rainfall': 620, 'temperature': 23.4, 'humidity': 52, 'note': 'Using weather from Dashrathgarh village.'},
        'ramgarh': {'rainfall': 800, 'temperature': 27.5, 'humidity': 68, 'note': 'Using weather from Ramgarh village.'},
        'sitapur': {'rainfall': 1050, 'temperature': 29.8, 'humidity': 82, 'note': 'Using weather from Sitapur village.'},
        'guntur': {'rainfall': 450, 'temperature': 35, 'humidity': 85, 'note': 'Using weather from Guntur village.'},
        'godavari': {'rainfall': 450, 'temperature': 22, 'humidity': 65, 'note': 'Using weather from Godavari village.'},
        'patna': {'rainfall': 1350, 'temperature': 30, 'humidity': 80, 'note': 'Using weather from Patna village.'},
        'madhira': {'rainfall': 900, 'temperature': 25, 'humidity': 65, 'note': 'Using weather from Madhira village.'},
        'sathupalli': {'rainfall': 1100, 'temperature': 29, 'humidity': 60, 'note': 'Using weather from Sathupalli village.'},
        'begumpur': {'rainfall': 480, 'temperature': 20.2, 'humidity': 42, 'note': 'Using weather from Begumpur village.'},
        'chandapur': {'rainfall': 560, 'temperature': 21.5, 'humidity': 54, 'note': 'Using weather from Chandapur village.'},
        'bajrangpur': {'rainfall': 920, 'temperature': 30.1, 'humidity': 78, 'note': 'Using weather from Bajrangpur village.'},
        'panchgaon': {'rainfall': 720, 'temperature': 27.0, 'humidity': 76, 'note': 'Using weather from Panchgaon village.'},
        'devli': {'rainfall': 450, 'temperature': 22.3, 'humidity': 48, 'note': 'Using weather from Devli village.'},
        'khairpur': {'rainfall': 800, 'temperature': 28.5, 'humidity': 68, 'note': 'Using weather from Khairpur village.'},
        'raipur': {'rainfall': 380, 'temperature': 19.1, 'humidity': 38, 'note': 'Using weather from Raipur village.'},
        'jamunpur': {'rainfall': 750, 'temperature': 28.2, 'humidity': 66, 'note': 'Using weather from Jamunpur village.'}
    }

    if key in weather_map:
        weather = weather_map[key].copy()
        if country and state and district:
            weather['note'] = f"Using estimated weather for {location}, {district}, {state}, {country}."
        return weather

    if 'hill' in key or 'pahad' in key or 'giri' in key or 'nagar' in key and 'hill' in key:
        return {'rainfall': 1100, 'temperature': 22, 'humidity': 75, 'note': 'Estimated weather for a hill region.'}
    if 'dry' in key or 'maru' in key or 'sandy' in key or 'desert' in key:
        return {'rainfall': 520, 'temperature': 33, 'humidity': 40, 'note': 'Estimated weather for a dry region.'}
    if 'river' in key or 'nadi' in key or 'tal' in key or 'ganj' in key:
        return {'rainfall': 1000, 'temperature': 28, 'humidity': 72, 'note': 'Estimated weather for a river plain region.'}
    if 'east' in key or 'south' in key or 'coast' in key:
        return {'rainfall': 1200, 'temperature': 28, 'humidity': 78, 'note': 'Estimated weather for a warmer, humid region.'}
    if 'north' in key or 'cold' in key or 'barf' in key or 'snow' in key:
        return {'rainfall': 900, 'temperature': 22, 'humidity': 70, 'note': 'Estimated weather for a cooler region.'}

    first_letter = key[0]
    if first_letter in 'abcdefghijk':
        return {'rainfall': 950, 'temperature': 27, 'humidity': 68, 'note': 'Using a general weather estimate for your location.'}
    if first_letter in 'lmnop':
        return {'rainfall': 850, 'temperature': 26, 'humidity': 66, 'note': 'Using a general weather estimate for your location.'}
    return {'rainfall': 780, 'temperature': 29, 'humidity': 62, 'note': 'Using a general weather estimate for your location.'}
