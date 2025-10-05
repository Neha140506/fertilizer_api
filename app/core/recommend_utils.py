import pandas as pd
from .weather_utils import get_location, get_weather_forecast

recommendation_map = {
    0: {"name": "Low-dose Zinc Sulfate + DAP", "pattern": "Basal application before transplanting.", "duration": "Single application during the nursery phase."},
    1: {"name": "Urea (split doses)", "pattern": "Top-dressing application in standing water.", "duration": "Apply at 20-25 and 40-45 days after transplanting."},
    2: {"name": "MOP + reduced Urea", "pattern": "Broadcast evenly before the flowering stage begins.", "duration": "Single application at the panicle initiation stage."},
    3: {"name": "DAP + Potash", "pattern": "Apply full dose as basal application at the time of sowing.", "duration": "Single application during sowing."},
    4: {"name": "Urea (first top-dressing)", "pattern": "Broadcast after first irrigation.", "duration": "Apply 20-25 days after sowing."},
    5: {"name": "Urea (second top-dressing)", "pattern": "Broadcast before flowering.", "duration": "Apply 45-50 days after sowing."},
    6: {"name": "General NPK mix", "pattern": "Follow manufacturer’s instructions.", "duration": "Apply during specified growth stage."}
}

def recommend_fertilizer(soil_type, crop_type, growth_stage, manual_location, model, preprocessor):
    api_key = "56zeliKsA2IUoa3FXrr9mAuHZ7LnWx8K"

    if manual_location.strip():
        location_for_api = manual_location.strip()
    else:
        lat, lon, city, region = get_location()
        if lat is None:
            return {"error": "Could not determine location automatically."}
        location_for_api = f"{lat},{lon}"

    avg_temp, avg_humidity, forecast_summary, rain_days = get_weather_forecast(location_for_api, api_key)

    input_data = pd.DataFrame({
        'soil_type': [soil_type],
        'crop_type': [crop_type],
        'growth_stage': [growth_stage],
        'avg_temp': [avg_temp],
        'avg_humidity': [avg_humidity]
    })
    input_processed = preprocessor.transform(input_data)
    prediction_id = model.predict(input_processed)[0]
    rec = recommendation_map.get(prediction_id)

    return {
        "location": location_for_api,
        "forecast": forecast_summary,
        "fertilizer": rec["name"],
        "pattern": rec["pattern"],
        "duration": rec["duration"]
    }
