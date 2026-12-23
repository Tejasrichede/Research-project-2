import streamlit as st
import pandas as pd
from utils.ml_model import get_crop_forecast_model
from utils.database import Database
from utils.recommendations import generate_recommendations
from utils.translations import translate, translate_text_or_key
from utils.weather import get_location_weather
from utils.location_data import countries, states, districts, villages

def render():
    """Render the Forecast page"""
    
    st.markdown(f"""
    <div class="card">
        <h1 style="color: #2d7a4a;">{translate('forecast_title')}</h1>
        <p>{translate('forecast_subtitle')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize models and database
    model = get_crop_forecast_model()
    db = Database()
    
    # Input Form in Columns for better layout
    col1, col2 = st.columns(2)
    
    crop_options = ["Rice", "Wheat", "Maize", "Millet", "Sorghum", "Pulses"]
    season_options = ["Kharif", "Rabi", "Summer"]
    soil_options = ["Loamy", "Sandy", "Clay", "Silty"]
    irrigation_options = ["Drip", "Flood", "Sprinkler", "Rainfed"]
    
    with col1:
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_farmer_info_title')}</h3>""", unsafe_allow_html=True)
        farmer_name = st.text_input(
            translate('forecast_farmer_name_label'),
            placeholder=translate('forecast_farmer_name_placeholder')
        )
        country = st.selectbox(translate('forecast_country_label'), countries(), key='forecast_country')
        state_options = states(country)
        state = st.selectbox(translate('forecast_state_label'), state_options, key='forecast_state')
        district_options = districts(country, state)
        district = st.selectbox(translate('forecast_district_label'), district_options, key='forecast_district')
        village_options = villages(country, state, district)
        village = st.selectbox(translate('forecast_village_label'), village_options, key='forecast_village')
    
    with col2:
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_crop_details_title')}</h3>""", unsafe_allow_html=True)
        crop_type = st.selectbox(
            translate('forecast_crop_type_label'),
            crop_options,
            format_func=lambda x: translate(f'forecast_crop_{x.lower()}')
        )
        farm_area = st.number_input(
            translate('forecast_farm_area_label'),
            min_value=0.1,
            max_value=100.0,
            value=1.0,
            step=0.5
        )
    
    col1, col2 = st.columns(2)
    
    location_signature = (country, state, district, village)
    if st.session_state.get('forecast_weather_signature') != location_signature:
        village_weather = get_location_weather(village, district, state, country)
        st.session_state['forecast_rainfall'] = min(2000, max(400, int(round(village_weather['rainfall']))))
        st.session_state['forecast_temperature'] = min(40, max(10, int(round(village_weather['temperature']))))
        st.session_state['forecast_humidity'] = min(95, max(30, int(round(village_weather['humidity']))))
        st.session_state['forecast_weather_signature'] = location_signature
    else:
        village_weather = get_location_weather(village, district, state, country)

    with col1:
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_weather_title')}</h3>""", unsafe_allow_html=True)
        if village and village.strip():
            st.caption(village_weather.get('note', ''))
        rainfall = st.slider(
            translate('forecast_rainfall_label'),
            min_value=400,
            max_value=2000,
            step=50,
            key='forecast_rainfall'
        )
        temperature = st.slider(
            translate('forecast_temperature_label'),
            min_value=10,
            max_value=40,
            step=1,
            key='forecast_temperature'
        )
        humidity = st.slider(
            translate('forecast_humidity_label'),
            min_value=30,
            max_value=95,
            step=5,
            key='forecast_humidity'
        )
    
    with col2:
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_season_soil_title')}</h3>""", unsafe_allow_html=True)
        season = st.selectbox(
            translate('forecast_season_label'),
            season_options,
            format_func=lambda x: translate(f'forecast_season_{x.lower()}')
        )
        soil_type = st.selectbox(
            translate('forecast_soil_type_label'),
            soil_options,
            format_func=lambda x: translate(f'forecast_soil_{x.lower()}')
        )
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_practices_title')}</h3>""", unsafe_allow_html=True)
        irrigation_type = st.selectbox(
            translate('forecast_irrigation_label'),
            irrigation_options,
            format_func=lambda x: translate(f'forecast_irrigation_{x.lower()}')
        )
        fertilizer_usage = st.slider(
            translate('forecast_fertilizer_label'),
            min_value=0,
            max_value=200,
            value=100,
            step=10
        )
    
    with col2:
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_history_title')}</h3>""", unsafe_allow_html=True)
        previous_yield = st.slider(
            translate('forecast_previous_yield_label'),
            min_value=0.5,
            max_value=8.0,
            value=2.5,
            step=0.5
        )
    
    # Predict Button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        predict_button = st.button(translate('forecast_generate_button'), use_container_width=True, key="predict_btn")
    
    if predict_button:
        # Validation
        if not farmer_name or not country or not state or not district or not village:
            st.error(translate('forecast_validation_error'))
        else:
            # Show loading state
            with st.spinner(translate('forecast_loading_text')):
                # Prepare input data
                input_data = {
                    'farmer_name': farmer_name,
                    'country': country,
                    'state': state,
                    'district': district,
                    'village': village,
                    'crop_type': crop_type,
                    'farm_area': farm_area,
                    'rainfall': rainfall,
                    'temperature': temperature,
                    'humidity': humidity,
                    'season': season,
                    'soil_type': soil_type,
                    'irrigation_type': irrigation_type,
                    'fertilizer_usage': fertilizer_usage,
                    'previous_yield': previous_yield,
                }
                
                # Make predictions
                predictions = model.predict(input_data)
                
                # Generate recommendations
                recommendations = generate_recommendations(input_data, predictions)
                
                # Save to database
                save_data = {
                    **input_data,
                    **predictions,
                    'recommendations': recommendations
                }
                db.save_prediction(save_data)
            
            # Display Results
            st.markdown("---")
            st.markdown(f"""
            <div class="card" style="background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%); border-left: 4px solid #27ae60;">
                <h2 style="color: #155724;">{translate('forecast_complete_title')}</h2>
                <p style="color: #155724;">{translate('forecast_saved_text')}</p>
            </div>
            """, unsafe_allow_html=True)
            
            demand = predictions['demand_prediction']
            demand_local = translate(f'forecast_demand_{demand.lower()}')
            demand_emoji = "📈" if demand == "High" else "→" if demand == "Medium" else "📉"
            
            risk = predictions['risk_level']
            risk_local = translate(f'forecast_risk_{risk.lower()}')
            if risk == 'Low':
                risk_color = '#27ae60'
                risk_icon = '✅'
            elif risk == 'Medium':
                risk_color = '#f39c12'
                risk_icon = '⚠️'
            else:
                risk_color = '#e74c3c'
                risk_icon = '❌'
            
            # Results in Columns
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div class="card" style="text-align: center;">
                    <h3 style="color: #2d7a4a;">{translate('forecast_expected_yield_title')}</h3>
                    <div class="metric-value" style="color: #27ae60;">{predictions['predicted_yield']} {translate('unit_tons_per_ha')}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="card" style="text-align: center;">
                    <h3 style="color: #2d7a4a;">{translate('forecast_market_demand_title')}</h3>
                    <div class="metric-value" style="color: #f39c12;">{demand_emoji} {demand_local}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="card" style="text-align: center;">
                    <h3 style="color: #2d7a4a;">{translate('forecast_risk_level_title')}</h3>
                    <div class="metric-value" style="color: {risk_color};">{risk_icon} {risk_local}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="card" style="text-align: center;">
                    <h3 style="color: #2d7a4a;">{translate('forecast_confidence_title')}</h3>
                    <div class="metric-value" style="color: #3498db;">{predictions['confidence_score']}%</div>
                </div>
                """, unsafe_allow_html=True)
            
            # Recommendations Section
            st.markdown("---")
            st.markdown(f"""
            <h2 style="color: #2d7a4a;">{translate('forecast_recommendations_title')}</h2>
            """, unsafe_allow_html=True)
            
            for rec in recommendations:
                priority_color = {
                    'Critical': '#e74c3c',
                    'High': '#f39c12',
                    'Medium': '#3498db',
                    'Low': '#27ae60'
                }.get(rec['priority'], '#666')
                
                st.markdown(f"""
                <div class="recommendation-box" style="border-left: 4px solid {priority_color};">
                    <h4 style="color: {priority_color}; margin: 0;">{translate_text_or_key(rec['category'])} 
                    <span style="font-size: 0.8em; color: {priority_color};">[{rec['priority']}]</span></h4>
                    <p style="margin: 10px 0 0 0; color: #333;">{translate_text_or_key(rec['message'])}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Input Summary Table
            st.markdown("---")
            st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('forecast_input_summary_title')}</h3>""", unsafe_allow_html=True)
            
            summary_data = {
                translate('forecast_summary_parameter'): [
                    translate('forecast_farmer_name_label'),
                    translate('forecast_country_label'),
                    translate('forecast_state_label'),
                    translate('forecast_district_label'),
                    translate('forecast_village_label'),
                    translate('forecast_crop_type_label'),
                    translate('forecast_farm_area_label'),
                    translate('forecast_season_label'),
                    translate('forecast_soil_type_label'),
                    translate('forecast_rainfall_label'),
                    translate('forecast_temperature_label'),
                    translate('forecast_humidity_label'),
                    translate('forecast_irrigation_label'),
                    translate('forecast_fertilizer_label'),
                    translate('forecast_previous_yield_label')
                ],
                translate('forecast_summary_value'): [
                    farmer_name,
                    country,
                    state,
                    district,
                    village,
                    translate(f'forecast_crop_{crop_type.lower()}'),
                    farm_area,
                    translate(f'forecast_season_{season.lower()}'),
                    translate(f'forecast_soil_{soil_type.lower()}'),
                    rainfall,
                    temperature,
                    humidity,
                    translate(f'forecast_irrigation_{irrigation_type.lower()}'),
                    fertilizer_usage,
                    previous_yield
                ]
            }
            
            summary_df = pd.DataFrame(summary_data)
            st.dataframe(summary_df, use_container_width=True, hide_index=True)
