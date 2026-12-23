import streamlit as st
import os
import sys
from utils.styles import apply_custom_styles
from utils.translations import translate

# Set page config
st.set_page_config(
    page_title="Offline AI Crop Forecasting",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Keep the app on a predictable local port for consistent access.
# Use the same local-only start command every time:
# streamlit run app.py --server.address 127.0.0.1 --server.port 8503

# Apply custom styles
st.markdown(apply_custom_styles(), unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'Home'
if 'language' not in st.session_state:
    st.session_state.language = 'English'
if 'voice_assistant_open' not in st.session_state:
    st.session_state.voice_assistant_open = False

# Sidebar navigation
st.sidebar.title(translate('sidebar_title'))
st.sidebar.markdown("---")

language = st.sidebar.selectbox(
    translate('language_selector_label'),
    ["English", "Hindi", "Telugu"],
    index=["English", "Hindi", "Telugu"].index(st.session_state.language)
)
st.session_state.language = language
st.sidebar.caption(translate('language_selector_help'))

if st.session_state.voice_assistant_open:
    st.sidebar.markdown("---")
    if st.sidebar.button(translate('voice_back_to_app'), use_container_width=True):
        st.session_state.voice_assistant_open = False
        st.rerun()

    from pages import voice_assistant
    voice_assistant.render()
else:
    nav_pages = {
        'Home': translate('nav_home'),
        'About': translate('nav_about'),
        'Forecast': translate('nav_forecast'),
        'Dashboard': translate('nav_dashboard'),
        'History': translate('nav_history'),
    }
    page_keys = list(nav_pages)
    if st.session_state.page not in nav_pages:
        st.session_state.page = 'Home'
    selected_page_label = st.sidebar.radio(
        translate('nav_navigate'),
        list(nav_pages.values()),
        index=page_keys.index(st.session_state.page),
        label_visibility="collapsed",
    )
    selected_page = next(key for key, label in nav_pages.items() if label == selected_page_label)
    st.session_state.page = selected_page

    st.sidebar.markdown("---")
    if st.sidebar.button(
        translate('nav_voice_assistant'),
        use_container_width=True,
        key='open_voice_assistant',
    ):
        st.session_state.voice_assistant_open = True
        st.rerun()
    st.sidebar.markdown("---")
    st.sidebar.info(translate('sidebar_info'))

    # Route to the selected standard page.
    if selected_page == "Home":
        from pages import home
        home.render()
    elif selected_page == "About":
        from pages import about
        about.render()
    elif selected_page == "Forecast":
        from pages import forecast
        forecast.render()
    elif selected_page == "Dashboard":
        from pages import dashboard
        dashboard.render()
    elif selected_page == "History":
        from pages import history
        history.render()

# Footer removed for a cleaner layout
