import streamlit as st
from utils.translations import translate

def render():
    """Render the Home page"""
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown(f"""
        <div style="padding: 40px 0;">
            <h1 style="font-size: 3em; color: #2d7a4a; margin-bottom: 20px; line-height: 1.2;">
                {translate('home_hero_title')}
            </h1>
            <p style="font-size: 1.2em; color: #555; margin-bottom: 30px; line-height: 1.6;">
                {translate('home_hero_subtitle')}
            </p>
        """, unsafe_allow_html=True)
        
        if st.button(translate('start_forecasting'), key="home_btn", use_container_width=True):
            st.session_state.page = "Forecast"
            st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #2d7a4a 0%, #1e5631 100%); 
                    border-radius: 20px; padding: 60px; text-align: center; 
                    color: white; font-size: 5em;">
            🌾🚜🌱
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown(f"""
    <h2 style="text-align: center; color: #2d7a4a; margin: 40px 0;">{translate('home_features_title')}</h2>
    """, unsafe_allow_html=True)
    
    features = [
        ("📱", 'home_feature1_title', 'home_feature1_desc'),
        ("🎯", 'home_feature2_title', 'home_feature2_desc'),
        ("💡", 'home_feature3_title', 'home_feature3_desc')
    ]
    
    cols = st.columns(3)
    for col, (emoji, title_key, desc_key) in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="card" style="text-align: center;">
                <h3 style="color: #2d7a4a; font-size: 2.5em; margin: 0;">{emoji}</h3>
                <h4>{translate(title_key)}</h4>
                <p>{translate(desc_key)}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown(f"""
    <div class="card">
        <h3 style="color: #2d7a4a;">{translate('home_benefits_title')}</h3>
        <ul>
            <li>{translate('home_benefit1')}</li>
            <li>{translate('home_benefit2')}</li>
            <li>{translate('home_benefit3')}</li>
            <li>{translate('home_benefit4')}</li>
            <li>{translate('home_benefit5')}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown(f"""
    <h2 style="text-align: center; color: #2d7a4a; margin: 40px 0;">{translate('home_how_title')}</h2>
    """, unsafe_allow_html=True)
    
    steps = [
        ('1️⃣', 'home_how_step1_title', 'home_how_step1_desc'),
        ('2️⃣', 'home_how_step2_title', 'home_how_step2_desc'),
        ('3️⃣', 'home_how_step3_title', 'home_how_step3_desc'),
        ('4️⃣', 'home_how_step4_title', 'home_how_step4_desc')
    ]
    
    cols = st.columns(4)
    for col, (emoji, title_key, desc_key) in zip(cols, steps):
        with col:
            st.markdown(f"""
            <div class="card" style="text-align: center;">
                <h3 style="font-size: 2em;">{emoji}</h3>
                <h4 style="color: #2d7a4a;">{translate(title_key)}</h4>
                <p style="font-size: 0.95em;">{translate(desc_key)}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown(f"""
    <div class="card" style="background: linear-gradient(135deg, #2d7a4a 0%, #1e5631 100%); 
                            color: white; text-align: center; padding: 40px;">
        <h2>{translate('home_cta_title')}</h2>
        <p style="font-size: 1.1em; margin: 20px 0;">{translate('home_cta_desc')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button(translate('cta_get_started'), key="home_cta", use_container_width=True):
        st.session_state.page = "Forecast"
        st.rerun()
