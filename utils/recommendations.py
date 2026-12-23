def generate_recommendations(input_data, predictions):
    """Generate farming recommendations based on predictions"""
    recommendations = []
    
    # Rainfall-based recommendations
    if input_data['rainfall'] < 600:
        recommendations.append({
            'category': 'recommendation_category_water_management',
            'message': 'recommendation_message_low_rainfall',
            'priority': 'High'
        })
    elif input_data['rainfall'] > 1800:
        recommendations.append({
            'category': 'recommendation_category_drainage',
            'message': 'recommendation_message_high_rainfall',
            'priority': 'High'
        })
    else:
        recommendations.append({
            'category': 'recommendation_category_water_management',
            'message': 'recommendation_message_optimal_rainfall',
            'priority': 'Low'
        })
    
    # Temperature-based recommendations
    if input_data['temperature'] < 18:
        recommendations.append({
            'category': 'recommendation_category_crop_selection',
            'message': 'recommendation_message_low_temperature',
            'priority': 'Medium'
        })
    elif input_data['temperature'] > 32:
        recommendations.append({
            'category': 'recommendation_category_heat_management',
            'message': 'recommendation_message_high_temperature',
            'priority': 'Medium'
        })
    
    # Risk-based recommendations
    if predictions['risk_level'] == 'High':
        recommendations.append({
            'category': 'recommendation_category_risk_management',
            'message': 'recommendation_message_high_risk',
            'priority': 'Critical'
        })
    elif predictions['risk_level'] == 'Medium':
        recommendations.append({
            'category': 'recommendation_category_risk_management',
            'message': 'recommendation_message_medium_risk',
            'priority': 'Medium'
        })
    else:
        recommendations.append({
            'category': 'recommendation_category_risk_management',
            'message': 'recommendation_message_low_risk',
            'priority': 'Low'
        })
    
    # Yield-based recommendations
    if predictions['predicted_yield'] < 2:
        recommendations.append({
            'category': 'recommendation_category_soil_fertilizer',
            'message': 'recommendation_message_low_yield',
            'priority': 'High'
        })
    elif predictions['predicted_yield'] > 5:
        recommendations.append({
            'category': 'recommendation_category_production',
            'message': 'recommendation_message_high_yield',
            'priority': 'Medium'
        })
    
    # Demand-based recommendations
    if predictions['demand_prediction'] == 'Low':
        recommendations.append({
            'category': 'recommendation_category_market_strategy',
            'message': 'recommendation_message_low_demand',
            'priority': 'Medium'
        })
    elif predictions['demand_prediction'] == 'High':
        recommendations.append({
            'category': 'recommendation_category_market_strategy',
            'message': 'recommendation_message_high_demand',
            'priority': 'High'
        })
    
    # Farm area recommendations
    if input_data['farm_area'] < 1:
        recommendations.append({
            'category': 'recommendation_category_farm_planning',
            'message': 'recommendation_message_small_farm_area',
            'priority': 'Medium'
        })
    
    # Irrigation type recommendations
    if input_data['irrigation_type'] == 'Rainfed':
        recommendations.append({
            'category': 'recommendation_category_infrastructure',
            'message': 'recommendation_message_rainfed',
            'priority': 'Medium'
        })
    
    return recommendations
