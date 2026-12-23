import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from utils.database import Database
import json
from utils.translations import translate

def render():
    """Render the Dashboard page"""
    
    st.markdown(f"""
    <div class="card">
        <h1 style="color: #2d7a4a;">📊 {translate('dashboard_title')}</h1>
        <p>{translate('dashboard_subtitle')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    db = Database()
    
    def localize_field(value, prefix):
        try:
            return translate(f'{prefix}_{value.lower()}')
        except Exception:
            return value
    
    # Get statistics
    stats = db.get_statistics()
    predictions_df = db.get_all_predictions()
    
    if stats['total'] == 0:
        st.warning(translate('dashboard_no_predictions'))
    else:
        # Key Metrics
        st.markdown(f"""<h2 style="color: #2d7a4a;">📈 {translate('dashboard_key_metrics')}</h2>""", unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">📋</div>
                <div class="metric-value">{stats['total']}</div>
                <div class="metric-label">{translate('dashboard_total_predictions')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            avg_yield = f"{stats['avg_yield']:.2f}" if stats['avg_yield'] is not None else translate('label_na')
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">🌾</div>
                <div class="metric-value">{avg_yield}</div>
                <div class="metric-label">{translate('dashboard_average_yield')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            most_crop = localize_field(stats['most_crop'], 'forecast_crop') if stats['most_crop'] else translate('label_na')
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">🌱</div>
                <div class="metric-value">{most_crop}</div>
                <div class="metric-label">{translate('dashboard_most_crop')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            risk_counts = stats['risk_distribution']
            high_risk = risk_counts.get('High', 0) if risk_counts else 0
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 2.5em;">⚠️</div>
                <div class="metric-value">{high_risk}</div>
                <div class="metric-label">{translate('dashboard_high_risk_predictions')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Charts
        st.markdown("---")
        st.markdown(f"""<h2 style="color: #2d7a4a;">📊 {translate('dashboard_analytics_title')}</h2>""", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Yield Analysis
            st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('dashboard_yield_distribution')}</h3>""", unsafe_allow_html=True)
            
            if len(predictions_df) > 0:
                fig_yield = go.Figure()
                fig_yield.add_trace(go.Histogram(
                    x=predictions_df['predicted_yield'],
                    nbinsx=15,
                    marker_color='#2d7a4a',
                    name=translate('dashboard_yield_distribution'),
                    opacity=0.75
                ))
                
                fig_yield.update_layout(
                    title=translate('dashboard_yield_distribution_title'),
                    xaxis_title=translate('dashboard_axis_yield'),
                    yaxis_title=translate('dashboard_axis_frequency'),
                    template='plotly_white',
                    height=350,
                    showlegend=False,
                    hovermode='x'
                )
                fig_yield.update_traces(marker_line_color='#1e5631', marker_line_width=1.5)
                st.plotly_chart(fig_yield, use_container_width=True)
        
        with col2:
            # Risk Distribution
            st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('dashboard_risk_distribution')}</h3>""", unsafe_allow_html=True)
            
            if len(predictions_df) > 0:
                risk_data = predictions_df['risk_level'].value_counts()
                colors = {'Low': '#27ae60', 'Medium': '#f39c12', 'High': '#e74c3c'}
                labels = [localize_field(r, 'forecast_risk') for r in risk_data.index]
                
                fig_risk = go.Figure(data=[go.Pie(
                    labels=labels,
                    values=risk_data.values,
                    marker=dict(colors=[colors.get(r, '#666') for r in risk_data.index]),
                    hole=0.3,
                    textposition='inside',
                    textinfo='label+percent'
                )])
                
                fig_risk.update_layout(
                    title=translate('dashboard_risk_distribution_title'),
                    template='plotly_white',
                    height=350,
                    showlegend=True
                )
                st.plotly_chart(fig_risk, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Crop Distribution
            st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('dashboard_crop_distribution')}</h3>""", unsafe_allow_html=True)
            
            if len(predictions_df) > 0:
                crop_data = predictions_df['crop_type'].value_counts().head(10)
                crop_labels = [localize_field(c, 'forecast_crop') for c in crop_data.index]
                
                fig_crop = go.Figure(data=[go.Bar(
                    x=crop_labels,
                    y=crop_data.values,
                    marker_color='#2d7a4a',
                    text=crop_data.values,
                    textposition='outside',
                    marker_line_color='#1e5631',
                    marker_line_width=1.5
                )])
                
                fig_crop.update_layout(
                    title=translate('dashboard_crop_distribution_title'),
                    xaxis_title=translate('dashboard_axis_crop'),
                    yaxis_title=translate('dashboard_axis_frequency'),
                    template='plotly_white',
                    height=350,
                    showlegend=False,
                    hovermode='x'
                )
                st.plotly_chart(fig_crop, use_container_width=True)
        
        with col2:
            # Demand Distribution
            st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('dashboard_demand_distribution')}</h3>""", unsafe_allow_html=True)
            
            if len(predictions_df) > 0:
                demand_data = predictions_df['demand_prediction'].value_counts()
                colors_demand = {'High': '#27ae60', 'Medium': '#f39c12', 'Low': '#e74c3c'}
                x_values = [localize_field(d, 'forecast_demand') for d in demand_data.index]
                
                fig_demand = go.Figure(data=[go.Bar(
                    x=x_values,
                    y=demand_data.values,
                    marker_color=[colors_demand.get(d, '#666') for d in demand_data.index],
                    text=demand_data.values,
                    textposition='outside',
                    marker_line_color='#333',
                    marker_line_width=1.5
                )])
                
                fig_demand.update_layout(
                    title=translate('dashboard_demand_distribution_title'),
                    xaxis_title=translate('dashboard_axis_demand'),
                    yaxis_title=translate('dashboard_axis_frequency'),
                    template='plotly_white',
                    height=350,
                    showlegend=False,
                    hovermode='x'
                )
                st.plotly_chart(fig_demand, use_container_width=True)
        
        # Season Analysis
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('dashboard_season_analysis')}</h3>""", unsafe_allow_html=True)
        
        if len(predictions_df) > 0:
            season_yield = predictions_df.groupby('season')['predicted_yield'].agg(['mean', 'count']).reset_index()
            season_yield['season'] = season_yield['season'].apply(lambda s: localize_field(s, 'forecast_season'))
            
            fig_season = go.Figure()
            
            fig_season.add_trace(go.Bar(
                x=season_yield['season'],
                y=season_yield['mean'],
                marker_color='#2d7a4a',
                text=season_yield['mean'].round(2),
                textposition='outside',
                name=translate('dashboard_axis_yield'),
                marker_line_color='#1e5631',
                marker_line_width=1.5
            ))
            
            fig_season.update_layout(
                title=translate('dashboard_season_analysis_title'),
                xaxis_title=translate('dashboard_axis_season'),
                yaxis_title=translate('dashboard_axis_yield'),
                template='plotly_white',
                height=350,
                showlegend=False,
                hovermode='x'
            )
            st.plotly_chart(fig_season, use_container_width=True)
        
        # Temporal Trend
        st.markdown("---")
        st.markdown(f"""<h3 style="color: #2d7a4a;">{translate('dashboard_trend_title')}</h3>""", unsafe_allow_html=True)
        
        if len(predictions_df) > 0:
            predictions_df_sorted = predictions_df.sort_values('timestamp')
            
            fig_trend = go.Figure()
            
            fig_trend.add_trace(go.Scatter(
                x=predictions_df_sorted['timestamp'],
                y=predictions_df_sorted['predicted_yield'],
                mode='lines+markers',
                name=translate('dashboard_trend_title'),
                line=dict(color='#2d7a4a', width=2),
                marker=dict(size=6)
            ))
            
            fig_trend.update_layout(
                title=translate('dashboard_trend_title'),
                xaxis_title=translate('dashboard_axis_date'),
                yaxis_title=translate('dashboard_axis_yield'),
                template='plotly_white',
                height=400,
                hovermode='x unified'
            )
            st.plotly_chart(fig_trend, use_container_width=True)
