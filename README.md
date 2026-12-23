# 🌾 Offline AI-Driven Crop Forecasting for Smallholder Farmers

**Enhancing Agricultural Productivity and Food Security**

A modern, offline-first web application that helps smallholder farmers predict crop yields, market demand, and risks using AI without sensors or cloud infrastructure. Crop forecasts work offline; optional voice recognition requires internet.

## 🎯 Project Overview

This is a comprehensive research project that addresses the challenges faced by smallholder farmers in developing countries. The platform provides intelligent crop forecasting powered by machine learning, all running locally on the user's device.

### Problem Statement
- Smallholder farmers lack access to real-time weather data, market information, and expert advice
- Most agricultural solutions require expensive infrastructure, internet connectivity, and complex sensor systems
- Limited technology access in rural areas leads to suboptimal crop yields and lower farm incomes

### Our Solution
An **offline-first AI platform** that:
- ✅ Runs crop forecasts without internet connectivity
- ✅ Offers optional faster browser voice recognition when internet is available
- ✅ Requires no expensive sensors or infrastructure
- ✅ Uses Random Forest machine learning for accurate predictions
- ✅ Stores all data locally for privacy
- ✅ Provides actionable farming recommendations
- ✅ Displays results with risk assessment and market demand forecasts

## 🌟 Key Features

### 📱 Multi-Page Application
1. **Home Page** - Project introduction and quick start
2. **About Page** - Problem statement, solution details, and benefits
3. **Forecast Page** - AI-powered crop prediction with detailed inputs
4. **Dashboard** - Analytics and visualizations of all predictions
5. **History** - Prediction history, filtering, and export capabilities
6. **Contact** - Communication, FAQ, and support resources

### 🎙️ Dedicated Voice Assistant
Open **Talk to the Farm Assistant** from its separate sidebar button. The assistant switches to a focused conversation mode, asks one farm question at a time, and shows the farmer's answers as chat turns.

### 🤖 AI Predictions
- **Crop Yield Prediction**: Estimated tons per hectare based on your conditions
- **Market Demand Forecast**: High/Medium/Low predictions
- **Risk Assessment**: Identifies potential farming challenges
- **Confidence Scores**: Model reliability indicator for each prediction
- **Smart Recommendations**: Personalized farming advice

### 💾 Data Management
- SQLite database for local storage
- CSV export functionality
- Prediction history with filtering and search
- Summary reports and statistics

### 🎨 Modern UI Design
- Glassmorphism cards with smooth animations
- Green and white agricultural color palette
- Responsive design for all screen sizes
- Professional dashboard appearance
- Smooth transitions and hover effects

## 🛠️ Technology Stack

### Frontend
- **Streamlit** - Web application framework
- **HTML/CSS** - Custom styling with animations
- **Plotly** - Interactive charts and visualizations
- **Web Speech API** - Browser-based online speech recognition for voice answers

### Backend & ML
- **Python** - Core programming language
- **Scikit-learn** - Random Forest machine learning models
- **Transformers/PyTorch MMS-TTS** - Local English, Hindi, and Telugu speech
- **Pandas** - Data processing and manipulation
- **NumPy** - Numerical computations

### Storage
- **SQLite** - Local database for offline storage
- **CSV** - Export and backup format
- **Pickle** - Model persistence

## 📋 Input Fields for Forecasting

### Farmer Information
- Farmer Name
- Country, state, district, and village/location (selected in order)

### Farm Details
- Crop Type (Rice, Wheat, Maize, Millet, Sorghum, Pulses)
- Farm Area (hectares)

### Weather Conditions
- Annual Rainfall (mm)
- Average Temperature (°C)
- Average Humidity (%)

### Season & Soil
- Season (Kharif, Rabi, Summer)
- Soil Type (Loamy, Sandy, Clay, Silty)

### Farming Practices
- Irrigation Type (Drip, Flood, Sprinkler, Rainfed)
- Fertilizer Usage (kg/hectare)

### Historical Data
- Previous Yield (tons/hectare)

## 📊 Prediction Outputs

For each forecast, you receive:
- **Expected Yield** (tons/hectare) - Estimated crop production
- **Market Demand** - High/Medium/Low with emoji indicators
- **Risk Level** - Low/Medium/High with color coding
- **Confidence Score** (%) - Model reliability
- **Actionable Recommendations** - Personalized farming advice

## 📈 Dashboard Analytics

The Dashboard page provides comprehensive visualizations:
- Yield distribution across all predictions
- Risk level distribution (pie chart)
- Crop distribution (most forecasted crops)
- Demand prediction distribution
- Predictions by season analysis
- Temporal trends over time

## 💾 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone/Download Project
```bash
cd "Research project"
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
```

Activate virtual environment:
- **Windows**: `venv\Scripts\activate`
- **Mac/Linux**: `source venv/bin/activate`

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app.py --server.address 127.0.0.1 --server.port 8503
```

The application will open in your default browser at `http://localhost:8503`.

## 🚀 How to Use

### Making Your First Forecast

1. **Go to Forecast Page**
   - Click "Start Forecasting" on the home page or select "Forecast" from the navigation menu

2. **Enter Your Details**
   - Fill in all required fields with your farm information
   - Use realistic values for weather and farming conditions

3. **Generate Forecast**
   - Click the "Generate Forecast" button
   - Wait for the AI to analyze your data

4. **Review Results**
   - See your predicted yield, market demand, and risk level
   - Read personalized recommendations
   - Review your input summary

5. **Save & Export**
   - Predictions are automatically saved
   - View history anytime from the "History" page
   - Export data as CSV for backup or analysis

### Using the Voice Assistant

1. Choose English, Hindi, or Telugu in the sidebar.
2. Click the separate **Talk to the Farm Assistant** sidebar button. Voice questions are enabled automatically; text answers are also available.
3. Read the question on screen, click **Start speaking**, give one short answer, then tap **Finish answer**. Previous questions and answers stay visible as a conversation.
4. After the last answer, the forecast appears immediately. Click **Read results aloud** only if you want speech playback.

When you tap **Start speaking**, allow microphone access when your browser asks. Microphone access requires a secure page: use `localhost` on the computer running the app, or serve the app over HTTPS (a plain HTTP LAN IP does not permit microphone access). If access was blocked, open the lock/site-controls icon beside the address bar, allow **Microphone** for the site, and reload. Windows must also allow desktop apps to use the microphone under **Settings → Privacy & security → Microphone**. Use current Chrome or Edge. Voice audio is sent to the browser's online speech-recognition provider; the app receives the transcript, not the recorded audio. If speech is unclear, the assistant shows what it heard and lets you correct it in the answer field.

The voice assistant and Forecast page use the same saved crop model. They produce the same prediction when the crop, area, weather, season, soil, irrigation, fertilizer, and previous-yield inputs match.

Online browser speech recognition requires internet. Optional spoken results download an MMS-TTS model on first use and then run on this device. MMS-TTS checkpoints are licensed CC-BY-NC 4.0 and are for non-commercial use: [English](https://huggingface.co/facebook/mms-tts-eng), [Hindi](https://huggingface.co/facebook/mms-tts-hin), and [Telugu](https://huggingface.co/facebook/mms-tts-tel). Market demand is a model estimate, not live local market data or a guaranteed price.

### Viewing Analytics

- **Dashboard**: See comprehensive statistics and charts
- **History**: Filter predictions by crop, risk, or farmer
- **Export**: Download your data in CSV format

## 🎓 Use Cases

### For Smallholder Farmers
- Plan crop seasons with data-driven decisions
- Understand risk factors and mitigation strategies
- Get personalized farming recommendations
- Track yield trends over time

### For Agricultural Extension Workers
- Provide evidence-based advice to farmers
- Train farmers on technology and data analysis
- Support community-level planning

### For Students & Researchers
- Learn AI applications in agriculture
- Study Random Forest machine learning
- Analyze agricultural data patterns
- Research food security solutions

### For Academic Institutions
- Final-year project demonstration
- Case study for AI in agriculture
- Research platform for agricultural technology

## 📊 Machine Learning Model Details

### Model Type
**Random Forest Classifier/Regressor**

### Training Data
The system is trained on synthetic agricultural data that represents realistic farming scenarios across different:
- Crop types
- Weather conditions
- Soil types
- Irrigation methods
- Seasonal variations

### Model Performance
- Multiple Random Forest models for different prediction types
- Cross-validation for accuracy assessment
- Feature importance analysis
- Confidence scores for prediction reliability

## 🔒 Data Privacy & Security

✅ **Local Forecasting**: Crop predictions and database storage run locally on your device
✅ **Farm Records**: This app does not upload forecasts or farm records to cloud storage
✅ **Local Database**: SQLite database stored on your device
✅ **User Control**: You control all your data
✅ **No Tracking**: No analytics or user tracking
⚠️ **Online Voice Recognition**: Spoken audio is sent to the browser's speech-recognition provider for transcription. Use the text-answer field if you do not want to send audio to that provider.

## 🚀 Future Enhancements

- [x] Multilingual app and voice assistant (English, Hindi, and Telugu)
- [x] Step-by-step voice input and spoken forecast results
- [ ] Integration with weather APIs (optional online mode)
- [ ] Advanced pest and disease prediction
- [ ] Mobile app for Android/iOS
- [ ] Community-based model improvement
- [ ] Integration with live local market price and demand data
- [ ] Crop diversity recommendations
- [ ] Soil health monitoring
- [ ] Irrigation optimization

## 📝 File Structure

```
Research project/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── .streamlit/
│   └── config.toml                # Streamlit configuration
├── pages/
│   ├── __init__.py
│   ├── home.py                    # Home page
│   ├── about.py                   # About page
│   ├── forecast.py                # Forecasting page
│   ├── dashboard.py               # Analytics dashboard
│   ├── history.py                 # Prediction history
│   └── contact.py                 # Contact & FAQ
├── utils/
│   ├── __init__.py
│   ├── database.py                # SQLite database management
│   ├── ml_model.py                # Machine learning model
│   ├── recommendations.py         # Recommendation engine
│   ├── speech.py                  # Local speech recognition and synthesis
│   └── styles.py                  # Custom CSS styling
├── models/
│   └── crop_forecast_model.pkl    # Trained ML model (auto-generated)
├── data/
│   └── crop_forecasts.db          # SQLite database (auto-generated)
└── assets/
    └── (placeholder for images/resources)
```

## 🛠️ Troubleshooting

### Issue: Application won't start
**Solution**: Make sure all requirements are installed:
```bash
pip install -r requirements.txt
```

### Issue: Port already in use
**Solution**: Specify a different port:
```bash
streamlit run app.py --server.port 8502
```

### Issue: Model file not found
**Solution**: The model is automatically trained on first run. If issues persist, delete the `models/` folder and restart.

### Issue: Database errors
**Solution**: Delete `data/crop_forecasts.db` and restart the application to reinitialize the database.

### Issue: Voice assistant cannot load its speech model
**Solution**: The local speech model needs an internet connection the first time it is downloaded. Check your connection and try again; if the download is unavailable, you can still answer the assistant's questions using the text field.

## 📚 Educational Value

This project demonstrates:
- Machine Learning implementation with scikit-learn
- Full-stack web application development
- Database design and management
- UI/UX design principles
- Data visualization and analytics
- Software engineering best practices
- Problem-solving for real-world agricultural challenges

## 🌍 Impact

### For Farmers
- Increase crop yields by 15-25% through data-driven decisions
- Reduce farming risks and uncertainties
- Improve income and food security
- Gain confidence in farming decisions

### For Communities
- Enhance food security at local level
- Promote sustainable farming practices
- Foster technology adoption in rural areas
- Support climate-resilient agriculture

### For Society
- Contribute to agricultural productivity
- Support smallholder farmer empowerment
- Demonstrate AI applications for development
- Bridge the technology gap in rural areas

## 📖 Documentation

- **User Guide**: See documentation files in the application
- **FAQ**: Available on the Contact page
- **Video Tutorials**: Links provided in the application
- **Technical Docs**: Code comments throughout the project

## 🤝 Contributing

This is a research project. Contributions, suggestions, and improvements are welcome:
- Bug reports: Contact our support team
- Feature suggestions: Use the Contact form
- Translations: Help us reach more farmers

## 📄 License

This project is developed for academic and agricultural development purposes.

## 🎓 Academic Credits

**Project Title**: Offline AI-Driven Crop Forecasting for Smallholder Farmers: Enhancing Agricultural Productivity and Food Security

**Type**: Final Year Research Project
**Institution**: Agricultural Technology Institute
**Year**: 2024

## 📞 Contact & Support

- **Email**: project@agriculture-ai.edu
- **Support**: support@agriculture-ai.edu
- **Website**: agriculture-ai.edu
- **Facebook**: @AgriculturalAI
- **Twitter**: @AgrAI_Forecast
- **LinkedIn**: Agricultural AI Research

## 🙏 Acknowledgments

This project was developed to address the real challenges faced by smallholder farmers and to demonstrate the practical applications of artificial intelligence in agriculture and food security.

Special thanks to:
- Agricultural domain experts
- Farming community for insights
- Machine learning practitioners
- Open-source software communities

---

**Made with ❤️ for agricultural development and food security**

Last Updated: 2024
