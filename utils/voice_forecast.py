"""Turns spoken answers into risk, demand and suggestions.

THIS IS THE ONLY FILE TO CHANGE to use your trained model.
get_forecast() currently uses simple TEST RULES, not your Random Forest.
Keep the returned keys the same. Set is_test to False once your model is connected.
"""

# Rough values behind the low / medium / high answers. Adjust to your region.
RAIN_MM = {"low": 400.0, "medium": 800.0, "high": 1200.0}
TEMP_C = {"low": 20.0, "medium": 27.0, "high": 35.0}
HUMIDITY = {"low": 40.0, "medium": 65.0, "high": 85.0}
FERTILIZER = {"low": 50.0, "medium": 100.0, "high": 150.0}
PREV_YIELD = {"low": 2.0, "medium": 3.5, "high": 5.0}


def to_model_inputs(a):
    """Same column names as your forecast history."""
    return {
        "crop_type": a["crop"], "farm_area": round(a["area"] * 0.4047, 2),
        "season": a["season"], "soil_type": a["soil"], "irrigation_type": a["irrigation"],
        "rainfall": RAIN_MM[a["rain"]], "temperature": TEMP_C[a["heat"]],
        "humidity": HUMIDITY[a["humidity"]], "fertilizer_usage": FERTILIZER[a["fertilizer"]],
        "previous_yield": PREV_YIELD[a["previous"]],
    }


def get_forecast(answers):
    x = to_model_inputs(answers)
    dry = x["rainfall"] < 600
    points = 0
    points += 2 if dry and x["irrigation_type"] == "Rainfed" else (1 if dry else 0)
    points += 1 if x["temperature"] > 32 else 0
    points += 1 if x["previous_yield"] < 2.5 else 0
    points += 1 if x["humidity"] > 80 else 0
    risk = "High" if points >= 3 else "Medium" if points >= 1 else "Low"

    demand = "High" if x["crop_type"] in ("Rice", "Wheat", "Pulses") else "Medium"

    tips = []
    if dry:
        tips.append("water")
    if x["irrigation_type"] in ("Rainfed", "Flood"):
        tips.append("drip")
    if x["temperature"] > 32:
        tips.append("heat")
    if x["humidity"] > 80:
        tips.append("pest")
    if x["fertilizer_usage"] != 100:
        tips.append("soil")
    return {"risk": risk, "demand": demand, "tips": tips[:3] or ["keep"], "is_test": True}
