def get_recommendations(irrigation_method, fertilizer_type, total_emission=None, breakdown=None):
    recommendations = []
    
    # Emission-based recommendations
    if total_emission is not None and breakdown is not None:
        irrigation_emission = breakdown.get('irrigation', 0)
        fertilizer_emission = breakdown.get('fertilizer', 0)
        
        # High emission thresholds (can be adjusted based on typical values)
        high_irrigation_threshold = 100  # kg CO2
        high_fertilizer_threshold = 50   # kg CO2
        
        if irrigation_emission > high_irrigation_threshold:
            recommendations.append(f"Your irrigation emissions are high ({irrigation_emission:.2f} kg CO2). Consider switching to more efficient methods like Drip or Subsurface Drip irrigation.")
        if fertilizer_emission > high_fertilizer_threshold:
            recommendations.append(f"Your fertilizer emissions are high ({fertilizer_emission:.2f} kg CO2). Switch to Organic, Manure, or Compost fertilizers for lower emissions.")
        
        # Compare emission sources
        if irrigation_emission > fertilizer_emission * 2:
            recommendations.append("Irrigation is your primary emission source. Focus on improving irrigation efficiency.")
        elif fertilizer_emission > irrigation_emission * 2:
            recommendations.append("Fertilizer is your primary emission source. Consider reducing fertilizer use or switching to organic options.")
    
    # Method-specific recommendations (fallback if no emission data)
    if irrigation_method == 'Flood':
        recommendations.append("Switch to drip irrigation for better water efficiency and lower carbon emissions.")
    if irrigation_method == 'Manual':
        recommendations.append("Upgrade from manual irrigation to automated systems like Drip or Sprinkler for better efficiency.")
    if fertilizer_type == 'Chemical':
        recommendations.append("Use organic fertilizers, manure, or compost to reduce greenhouse gas emissions.")
    
    # General recommendations
    recommendations.append("Consider installing solar-powered pumps for irrigation to minimize fossil fuel use.")
    recommendations.append("Adopt precision farming techniques to optimize resource use.")
    
    return recommendations
