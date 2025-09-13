import pandas as pd
import os

def load_data():
    base_path = os.path.join(os.path.dirname(__file__), '..', 'data')
    crop_df = pd.read_csv(os.path.join(base_path, 'crop_emission_factors.csv'))
    fert_df = pd.read_csv(os.path.join(base_path, 'fertilizer_data.csv'))
    irr_df = pd.read_csv(os.path.join(base_path, 'irrigation_data.csv'))
    soil_df = pd.read_csv(os.path.join(base_path, 'soil_emission_factors.csv'))
    weather_df = pd.read_csv(os.path.join(base_path, 'weather_factors.csv'))
    return crop_df, fert_df, irr_df, soil_df, weather_df

def calculate_footprint(crop, irrigation_hours, irrigation_method, fertilizer_type, fertilizer_kg, soil_type, weather, land_area):
    crop_df, fert_df, irr_df, soil_df, weather_df = load_data()

    crop_factor = crop_df[crop_df['crop'] == crop]['emission_per_hour_irrigation'].values[0]
    fert_factor = fert_df[fert_df['fertilizer_type'] == fertilizer_type]['emission_per_kg'].values[0]
    irr_efficiency = irr_df[irr_df['method'] == irrigation_method]['efficiency_factor'].values[0]
    soil_multiplier = soil_df[soil_df['soil_type'] == soil_type]['emission_multiplier'].values[0]
    weather_multiplier = weather_df[weather_df['weather'] == weather]['emission_multiplier'].values[0]

    # Emission calculation: irrigation emission = hours * crop_factor / efficiency (higher efficiency reduces emission)
    irr_emission = irrigation_hours * crop_factor / irr_efficiency
    fert_emission = fertilizer_kg * fert_factor
    base_emission = irr_emission + fert_emission

    # Apply soil and weather multipliers and scale by land area (hectares)
    # Scale up the result by 1000 to make emissions visible for small land areas
    total_emission = base_emission * soil_multiplier * weather_multiplier * land_area * 1000

    breakdown = {
        'irrigation': irr_emission * soil_multiplier * weather_multiplier * land_area * 1000,
        'fertilizer': fert_emission * soil_multiplier * weather_multiplier * land_area * 1000
    }
    return total_emission, breakdown
