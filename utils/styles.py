def apply_custom_styles():
    """Apply custom CSS styles to Streamlit app"""
    styles = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main Background */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8f5e9 100%);
    }
    
    /* Sidebar */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #ffffff 0%, #f1f8f6 100%);
    }

    [data-testid="stSidebarNav"] {
        display: none;
    }
    
    /* Header */
    .header-title {
        background: linear-gradient(135deg, #2d7a4a 0%, #1e5631 100%);
        color: white;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px rgba(45, 122, 74, 0.2);
        backdrop-filter: blur(10px);
    }
    
    .header-title h1 {
        margin: 0;
        font-size: 2.5em;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    /* Cards */
    .card {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 8px 32px rgba(45, 122, 74, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.5);
        transition: all 0.3s ease;
    }
    
    .card:hover {
        box-shadow: 0 12px 48px rgba(45, 122, 74, 0.2);
        transform: translateY(-2px);
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fffe 100%);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        border: 2px solid #e8f5e9;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-color: #2d7a4a;
        box-shadow: 0 10px 30px rgba(45, 122, 74, 0.15);
    }
    
    .metric-value {
        font-size: 2em;
        font-weight: 700;
        color: #2d7a4a;
        margin: 10px 0;
    }
    
    .metric-label {
        font-size: 0.9em;
        color: #666;
        font-weight: 500;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #2d7a4a 0%, #1e5631 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: 600;
        font-size: 1em;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(45, 122, 74, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(45, 122, 74, 0.4);
    }
    
    .stButton > button:active {
        transform: translateY(0px);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        border-radius: 10px !important;
        border: 2px solid #e0e0e0 !important;
        background-color: white !important;
        padding: 12px !important;
        font-size: 1em !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #2d7a4a !important;
        box-shadow: 0 0 0 3px rgba(45, 122, 74, 0.1) !important;
    }
    
    /* Risk Levels */
    .risk-low {
        color: #27ae60;
        font-weight: 600;
    }
    
    .risk-medium {
        color: #f39c12;
        font-weight: 600;
    }
    
    .risk-high {
        color: #e74c3c;
        font-weight: 600;
    }
    
    /* Risk Badge */
    .risk-badge {
        display: inline-block;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.9em;
    }
    
    .badge-low {
        background-color: #d4edda;
        color: #155724;
    }
    
    .badge-medium {
        background-color: #fff3cd;
        color: #856404;
    }
    
    .badge-high {
        background-color: #f8d7da;
        color: #721c24;
    }
    
    /* Recommendation Box */
    .recommendation-box {
        background: linear-gradient(135deg, rgba(45, 122, 74, 0.05) 0%, rgba(45, 122, 74, 0.02) 100%);
        border-left: 4px solid #2d7a4a;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        transition: all 0.3s ease;
    }
    
    .recommendation-box:hover {
        box-shadow: 0 4px 15px rgba(45, 122, 74, 0.1);
    }
    
    /* Charts Container */
    .chart-container {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(45, 122, 74, 0.1);
    }
    
    /* Tables */
    .stDataFrame {
        font-size: 0.9em !important;
    }
    
    /* Success Messages */
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #27ae60;
        margin: 10px 0;
    }
    
    /* Warning Messages */
    .warning-message {
        background-color: #fff3cd;
        color: #856404;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #f39c12;
        margin: 10px 0;
    }
    
    /* Error Messages */
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #e74c3c;
        margin: 10px 0;
    }
    
    /* Footer */
    .footer {
        background: linear-gradient(135deg, #2d7a4a 0%, #1e5631 100%);
        color: white;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin-top: 40px;
    }
    
    .footer p {
        margin: 5px 0;
        font-size: 0.9em;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    .animate-fade {
        animation: fadeIn 0.5s ease-in;
    }
    
    .animate-slide {
        animation: slideInLeft 0.5s ease-in;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .header-title h1 {
            font-size: 1.8em;
        }
        
        .card {
            padding: 15px;
        }
        
        .metric-value {
            font-size: 1.5em;
        }
    }
    </style>
    """
    return styles
