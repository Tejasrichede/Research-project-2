import streamlit as st
from utils.translations import translate

def render():
    """Render the About page"""

    st.markdown(f"""
    <div class="card">
        <h1 style="color: #2d7a4a;">{translate('about_title')}</h1>
        <p>{translate('about_intro')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
    <div class="card">
        <h2 style="color: #2d7a4a;">{translate('about_section_what_title')}</h2>
        <ul>
            <li>{translate('about_section_what_point1')}</li>
            <li>{translate('about_section_what_point2')}</li>
            <li>{translate('about_section_what_point3')}</li>
            <li>{translate('about_section_what_point4')}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
    <div class="card">
        <h2 style="color: #2d7a4a;">{translate('about_section_how_title')}</h2>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="card">
            <h3 style="color: #2d7a4a;">{translate('about_step1_title')}</h3>
            <p>{translate('about_step1_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="card">
            <h3 style="color: #2d7a4a;">{translate('about_step2_title')}</h3>
            <p>{translate('about_step2_desc')}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="card">
            <h3 style="color: #2d7a4a;">{translate('about_step3_title')}</h3>
            <p>{translate('about_step3_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="card">
            <h3 style="color: #2d7a4a;">{translate('about_step4_title')}</h3>
            <p>{translate('about_step4_desc')}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
    <div class="card">
        <h2 style="color: #2d7a4a;">{translate('about_section_useful_title')}</h2>
        <ul>
            <li>{translate('about_section_useful_point1')}</li>
            <li>{translate('about_section_useful_point2')}</li>
            <li>{translate('about_section_useful_point3')}</li>
            <li>{translate('about_section_useful_point4')}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
    <div class="card">
        <h2 style="color: #2d7a4a;">{translate('about_language_title')}</h2>
        <p>{translate('about_language_desc')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"""
    <div class="card" style="background: #f7f7f7; padding: 20px;">
        <h3 style="color: #2d7a4a;">📌 {translate('about_tip1')}</h3>
        <p>{translate('about_tip2')}</p>
        <p>{translate('about_tip3')}</p>
    </div>
    """, unsafe_allow_html=True)
