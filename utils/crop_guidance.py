"""Reference-condition checks used to explain a crop forecast."""


CROP_PROFILES = {
    'Rice': {
        'season': ('Kharif',),
        'soil': ('Clay', 'Loamy'),
        'rainfall': (1000, 2000),
        'temperature': (20, 35),
    },
    'Wheat': {
        'season': ('Rabi',),
        'soil': ('Loamy', 'Clay'),
        'rainfall': (400, 900),
        'temperature': (10, 25),
    },
    'Maize': {
        'season': ('Kharif', 'Summer'),
        'soil': ('Loamy', 'Silty'),
        'rainfall': (500, 1200),
        'temperature': (18, 32),
    },
    'Millet': {
        'season': ('Kharif', 'Summer'),
        'soil': ('Sandy', 'Loamy'),
        'rainfall': (300, 800),
        'temperature': (25, 35),
    },
    'Sorghum': {
        'season': ('Kharif', 'Summer'),
        'soil': ('Sandy', 'Loamy'),
        'rainfall': (300, 800),
        'temperature': (25, 35),
    },
    'Pulses': {
        'season': ('Kharif', 'Rabi'),
        'soil': ('Loamy', 'Sandy'),
        'rainfall': (400, 1000),
        'temperature': (18, 30),
    },
}


def assess_crop_suitability(input_data):
    """Compare a crop's season, soil, rainfall, and temperature to reference ranges."""
    crop = input_data['crop_type']
    profile = CROP_PROFILES[crop]
    checks = (
        ('season', input_data['season'], profile['season']),
        ('soil', input_data['soil_type'], profile['soil']),
        ('rainfall', input_data['rainfall'], profile['rainfall']),
        ('temperature', input_data['temperature'], profile['temperature']),
    )
    factors = []

    for factor, actual, expected in checks:
        if factor in ('season', 'soil'):
            matches = actual in expected
        else:
            matches = expected[0] <= actual <= expected[1]
        factors.append({
            'factor': factor,
            'actual': actual,
            'expected': expected,
            'matches': matches,
        })

    score = sum(factor['matches'] for factor in factors)
    if score >= 3:
        rating_key = 'voice_suitability_strong'
    elif score == 2:
        rating_key = 'voice_suitability_moderate'
    else:
        rating_key = 'voice_suitability_limited'

    return {'score': score, 'rating_key': rating_key, 'factors': factors}
