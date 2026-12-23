import streamlit as st
import pandas as pd
import json
from utils.database import Database
from datetime import datetime
from utils.translations import translate, translate_text_or_key

def render():
    """Render the History page"""
    
    st.markdown(f"""
    <div class="card">
        <h1 style="color: #2d7a4a;">📋 {translate('history_title')}</h1>
        <p>{translate('history_subtitle')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    db = Database()
    
    def localize_field(value, prefix):
        try:
            return translate(f'{prefix}_{value.lower()}')
        except Exception:
            return value
    
    predictions_df = db.get_all_predictions()
    
    if len(predictions_df) == 0:
        st.warning(translate('history_no_predictions'))
    else:
        # Display Statistics
        st.markdown(f"""<h2 style="color: #2d7a4a;">📊 {translate('history_summary_title')}</h2>""", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">📋</div>
                <div class="metric-value">{len(predictions_df)}</div>
                <div class="metric-label">{translate('history_total_forecasts')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            avg_yield = predictions_df['predicted_yield'].mean()
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">🌾</div>
                <div class="metric-value">{avg_yield:.2f}</div>
                <div class="metric-label">{translate('history_average_yield')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            unique_farmers = predictions_df['farmer_name'].nunique()
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">👨‍🌾</div>
                <div class="metric-value">{unique_farmers}</div>
                <div class="metric-label">{translate('history_unique_farmers')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Export Options
        st.markdown("---")
        st.markdown(f"""<h2 style="color: #2d7a4a;">{translate('history_export_title')}</h2>""", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button(translate('history_export_csv'), use_container_width=True):
                filename = db.export_csv()
                with open(filename, 'rb') as f:
                    st.download_button(
                        label=translate('history_export_csv'),
                        data=f.read(),
                        file_name=f"crop_forecasts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )
        
        with col2:
            if st.button(translate('history_export_report'), use_container_width=True):
                summary_text = generate_summary_report(predictions_df)
                st.download_button(
                    label=translate('history_export_report'),
                    data=summary_text,
                    file_name=f"forecast_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
        
        # Filters
        st.markdown("---")
        st.markdown(f"""<h2 style="color: #2d7a4a;">{translate('history_filter_title')}</h2>""", unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            filter_crop = st.multiselect(
                translate('history_filter_crop'),
                predictions_df['crop_type'].unique(),
                format_func=lambda x: translate(f'forecast_crop_{x.lower()}'),
                key="crop_filter"
            )
        
        with col2:
            filter_risk = st.multiselect(
                translate('history_filter_risk'),
                predictions_df['risk_level'].unique(),
                format_func=lambda x: translate(f'forecast_risk_{x.lower()}'),
                key="risk_filter"
            )
        
        with col3:
            filter_demand = st.multiselect(
                translate('history_filter_demand'),
                predictions_df['demand_prediction'].unique(),
                format_func=lambda x: translate(f'forecast_demand_{x.lower()}'),
                key="demand_filter"
            )
        
        with col4:
            filter_farmer = st.multiselect(
                translate('history_filter_farmer'),
                predictions_df['farmer_name'].unique(),
                key="farmer_filter"
            )
        
        # Apply filters
        filtered_df = predictions_df.copy()
        
        if filter_crop:
            filtered_df = filtered_df[filtered_df['crop_type'].isin(filter_crop)]
        
        if filter_risk:
            filtered_df = filtered_df[filtered_df['risk_level'].isin(filter_risk)]
        
        if filter_demand:
            filtered_df = filtered_df[filtered_df['demand_prediction'].isin(filter_demand)]
        
        if filter_farmer:
            filtered_df = filtered_df[filtered_df['farmer_name'].isin(filter_farmer)]
        
        # Display predictions table
        st.markdown("---")
        st.markdown(f"""<h2 style="color: #2d7a4a;">📋 {translate('history_all_predictions_title')} ({len(filtered_df)})</h2>""", unsafe_allow_html=True)
        
        if len(filtered_df) == 0:
            st.info(translate('history_no_filter_results'))
        else:
            # Prepare display dataframe
            display_df = filtered_df[[
                'timestamp', 'farmer_name', 'village', 'crop_type', 'farm_area',
                'predicted_yield', 'demand_prediction', 'risk_level', 'confidence_score'
            ]].copy()
            
            display_df.columns = [
                translate('history_detail_date'),
                translate('history_detail_farmer'),
                translate('history_detail_village'),
                translate('history_detail_crop'),
                translate('history_detail_area'),
                translate('history_detail_expected_yield'),
                translate('history_detail_demand'),
                translate('history_detail_risk_level'),
                translate('history_detail_confidence')
            ]
            
            # Format display
            display_df[translate('history_detail_expected_yield')] = display_df[translate('history_detail_expected_yield')].round(2)
            display_df[translate('history_detail_confidence')] = display_df[translate('history_detail_confidence')].round(0).astype(int)
            
            st.dataframe(display_df, use_container_width=True, hide_index=True)
        
        # Detailed View
        st.markdown("---")
        st.markdown(f"""<h2 style="color: #2d7a4a;">🔎 {translate('history_detailed_view_title')}</h2>""", unsafe_allow_html=True)
        
        if len(filtered_df) > 0:
            selected_idx = st.selectbox(
                translate('history_select_prediction_label'),
                range(len(filtered_df)),
                format_func=lambda x: f"{filtered_df.iloc[x]['farmer_name']} - {localize_field(filtered_df.iloc[x]['crop_type'], 'forecast_crop')} ({filtered_df.iloc[x]['timestamp']})"
            )
            
            selected_prediction = filtered_df.iloc[selected_idx]
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""<h4 style="color: #2d7a4a;">👨‍🌾 {translate('history_detail_farmer')}</h4>""", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="card">
                    <strong>{translate('history_detail_farmer')}:</strong> {selected_prediction['farmer_name']}<br>
                    <strong>Country:</strong> {selected_prediction.get('country', 'N/A')}<br>
                    <strong>State:</strong> {selected_prediction.get('state', 'N/A')}<br>
                    <strong>District:</strong> {selected_prediction.get('district', 'N/A')}<br>
                    <strong>{translate('history_detail_village')}:</strong> {selected_prediction['village']}<br>
                    <strong>{translate('history_detail_date')}:</strong> {selected_prediction['timestamp']}<br>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(f"""<h4 style="color: #2d7a4a;">🌾 {translate('history_detail_crop')}</h4>""", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="card">
                    <strong>{translate('history_detail_crop')}:</strong> {localize_field(selected_prediction['crop_type'], 'forecast_crop')}<br>
                    <strong>{translate('history_detail_area')}:</strong> {selected_prediction['farm_area']} {translate('unit_hectares')}<br>
                    <strong>{translate('history_detail_season')}:</strong> {localize_field(selected_prediction['season'], 'forecast_season')}<br>
                    <strong>{translate('history_detail_soil')}:</strong> {localize_field(selected_prediction['soil_type'], 'forecast_soil')}<br>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""<h4 style="color: #2d7a4a;">📊 {translate('history_detail_predictions')}</h4>""", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="card">
                    <strong>{translate('history_detail_rainfall')}:</strong> {selected_prediction['rainfall']} {translate('unit_mm')}<br>
                    <strong>{translate('history_detail_temperature')}:</strong> {selected_prediction['temperature']} {translate('unit_celsius')}<br>
                    <strong>{translate('history_detail_humidity')}:</strong> {selected_prediction['humidity']} {translate('unit_percent')}<br>
                    <strong>{translate('history_detail_irrigation')}:</strong> {localize_field(selected_prediction['irrigation_type'], 'forecast_irrigation')}<br>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(f"""<h4 style="color: #2d7a4a;">📈 {translate('history_detail_predictions')}</h4>""", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="card">
                    <strong>{translate('history_detail_expected_yield')}:</strong> {selected_prediction['predicted_yield']} {translate('unit_tons_per_ha')}<br>
                    <strong>{translate('history_detail_market_demand')}:</strong> {translate(f"forecast_demand_{selected_prediction['demand_prediction'].lower()}")}<br>
                    <strong>{translate('history_detail_risk_level')}:</strong> {translate(f"forecast_risk_{selected_prediction['risk_level'].lower()}")}<br>
                    <strong>{translate('history_detail_confidence')}:</strong> {selected_prediction['confidence_score']} {translate('unit_percent')}<br>
                </div>
                """, unsafe_allow_html=True)
            
            # Recommendations
            if selected_prediction['recommendations']:
                st.markdown(f"""<h4 style="color: #2d7a4a;">{translate('history_detail_recommendations_title')}</h4>""", unsafe_allow_html=True)
                
                try:
                    recommendations = json.loads(selected_prediction['recommendations'])
                    for rec in recommendations:
                        priority_color = {
                            'Critical': '#e74c3c',
                            'High': '#f39c12',
                            'Medium': '#3498db',
                            'Low': '#27ae60'
                        }.get(rec.get('priority', 'Medium'), '#666')
                        
                        st.markdown(f"""
                        <div class="recommendation-box" style="border-left: 4px solid {priority_color};">
                            <h4 style="color: {priority_color}; margin: 0;">{translate_text_or_key(rec.get('category', 'recommendation_category_advice'))} 
                            <span style="font-size: 0.8em; color: {priority_color};">[{rec.get('priority', 'Medium')}]</span></h4>
                            <p style="margin: 10px 0 0 0; color: #333;">{translate_text_or_key(rec.get('message', 'recommendation_message_unavailable'))}</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception:
                    st.info(translate('history_recommendations_data_not_available'))

def generate_summary_report(predictions_df):
    """Generate a text summary report"""
    report = "CROP FORECASTING SUMMARY REPORT\n"
    report += "=" * 50 + "\n\n"
    
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    report += "OVERVIEW\n"
    report += "-" * 50 + "\n"
    report += f"Total Predictions: {len(predictions_df)}\n"
    report += f"Average Yield: {predictions_df['predicted_yield'].mean():.2f} tons/hectare\n"
    report += f"Unique Farmers: {predictions_df['farmer_name'].nunique()}\n"
    report += f"Unique Villages: {predictions_df['village'].nunique()}\n\n"
    
    report += "CROP DISTRIBUTION\n"
    report += "-" * 50 + "\n"
    for crop, count in predictions_df['crop_type'].value_counts().items():
        report += f"{crop}: {count} predictions\n"
    
    report += "\nRISK DISTRIBUTION\n"
    report += "-" * 50 + "\n"
    for risk, count in predictions_df['risk_level'].value_counts().items():
        percentage = (count / len(predictions_df)) * 100
        report += f"{risk}: {count} predictions ({percentage:.1f}%)\n"
    
    report += "\nDEMAND DISTRIBUTION\n"
    report += "-" * 50 + "\n"
    for demand, count in predictions_df['demand_prediction'].value_counts().items():
        percentage = (count / len(predictions_df)) * 100
        report += f"{demand}: {count} predictions ({percentage:.1f}%)\n"
    
    return report
