import streamlit as st

def render():
    """Render the Contact page"""
    
    st.markdown("""
    <div class="card">
        <h1 style="color: #2d7a4a;">📞 Get In Touch</h1>
        <p>Have questions, feedback, or suggestions? We'd love to hear from you!</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        <h2 style="color: #2d7a4a;">📝 Send us a Message</h2>
        """, unsafe_allow_html=True)
        
        with st.form("contact_form"):
            name = st.text_input("Your Name", placeholder="Enter your full name")
            email = st.text_input("Email Address", placeholder="your.email@example.com")
            subject = st.selectbox("Subject", [
                "General Inquiry",
                "Bug Report",
                "Feature Request",
                "Partnership Proposal",
                "Training Request",
                "Other"
            ])
            message = st.text_area("Message", placeholder="Write your message here...", height=150)
            
            submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)
            
            if submitted:
                if not name or not email or not message:
                    st.error("❌ Please fill in all fields")
                else:
                    st.success("✅ Thank you for your message! We'll get back to you soon.")
                    st.info(f"Message from: {name} ({email})\nSubject: {subject}")
    
    with col2:
        st.markdown("""
        <h2 style="color: #2d7a4a;">📍 Get In Touch</h2>
        
        <div class="card">
            <h4 style="color: #2d7a4a;">🎓 Project Information</h4>
            <p>
                <strong>Title:</strong> Offline AI-Driven Crop Forecasting for Smallholder Farmers: 
                Enhancing Agricultural Productivity and Food Security
            </p>
            <p>
                <strong>Type:</strong> Final Year Research Project
            </p>
        </div>
        
        <div class="card">
            <h4 style="color: #2d7a4a;">🌐 Contact Details</h4>
            <p>
                <strong>📧 Email:</strong> <br>
                project@agriculture-ai.edu
            </p>
            <p>
                <strong>📱 Phone:</strong> <br>
                +1 (555) 123-4567
            </p>
            <p>
                <strong>🏫 University:</strong> <br>
                Agricultural Technology Institute
            </p>
        </div>
        
        <div class="card">
            <h4 style="color: #2d7a4a;">💼 Follow Us</h4>
            <p>
                Connect with us on social media to stay updated on new features and agricultural tips.
            </p>
            <p>
                🔗 <strong>Website:</strong> agriculture-ai.edu<br>
                📘 <strong>Facebook:</strong> @AgriculturalAI<br>
                🐦 <strong>Twitter:</strong> @AgrAI_Forecast<br>
                💼 <strong>LinkedIn:</strong> Agricultural AI Research
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # FAQ Section
    st.markdown("---")
    st.markdown("""
    <h2 style="color: #2d7a4a;">❓ Frequently Asked Questions</h2>
    """, unsafe_allow_html=True)
    
    faq_items = [
        (
            "Do I need internet to use this platform?",
            "Crop forecasts work offline after installation. Voice answers use the browser's online speech-recognition service and require internet; you can type answers instead."
        ),
        (
            "What crops are supported?",
            "Currently, the system supports: Rice, Wheat, Maize, Millet, Sorghum, and Pulses. More crops will be added in future updates."
        ),
        (
            "How accurate are the predictions?",
            "The predictions have a confidence score displayed with each forecast. The accuracy depends on the quality and accuracy of the input data you provide."
        ),
        (
            "Can I export my prediction history?",
            "Yes! You can export all your predictions as CSV files from the History page for backup or further analysis."
        ),
        (
            "Is my data secure?",
            "Yes. All data is stored locally on your device. No data is sent to external servers or cloud platforms."
        ),
        (
            "How often should I use this tool?",
            "You can use it as frequently as needed - for each new crop season, or whenever you want to plan your farming activities."
        ),
        (
            "Can multiple farmers use the same device?",
            "Yes. Each farmer can enter their own details, and all predictions are saved separately in the history."
        ),
        (
            "What if I make a mistake entering data?",
            "You can always make another prediction with corrected data. All predictions are saved, so you can compare results."
        ),
    ]
    
    for i, (question, answer) in enumerate(faq_items):
        with st.expander(f"❓ {question}", expanded=False):
            st.markdown(answer)
    
    # Support Resources
    st.markdown("---")
    st.markdown("""
    <h2 style="color: #2d7a4a;">📚 Support & Resources</h2>
    
    <div class="card">
        <h4 style="color: #2d7a4a;">📖 User Guide</h4>
        <p>
            Visit our detailed user guide for step-by-step instructions on how to use each feature 
            of the platform: <strong>docs/user_guide.pdf</strong>
        </p>
    </div>
    
    <div class="card">
        <h4 style="color: #2d7a4a;">🎓 Training Videos</h4>
        <p>
            Watch our tutorial videos to learn how to get the most out of the platform: 
            <strong>youtube.com/@agriculture-ai</strong>
        </p>
    </div>
    
    <div class="card">
        <h4 style="color: #2d7a4a;">🔧 Technical Support</h4>
        <p>
            Having technical issues? Check our troubleshooting guide or contact our support team: 
            <strong>support@agriculture-ai.edu</strong>
        </p>
    </div>
    
    <div class="card">
        <h4 style="color: #2d7a4a;">🤝 Community Forum</h4>
        <p>
            Join our community of farmers and researchers to share experiences and tips: 
            <strong>forum.agriculture-ai.edu</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Newsletter Signup
    st.markdown("---")
    st.markdown("""
    <div class="card" style="background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); border-left: 4px solid #27ae60;">
        <h3 style="color: #1b5e20;">📧 Subscribe to Our Newsletter</h3>
        <p style="color: #1b5e20;">
            Get weekly tips, feature updates, and agricultural insights delivered to your inbox.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    with col1:
        newsletter_email = st.text_input("Enter your email", placeholder="your@email.com")
    with col2:
        if st.button("Subscribe", use_container_width=True):
            if newsletter_email:
                st.success(f"✅ Thank you for subscribing! Check your email at {newsletter_email}")
            else:
                st.error("Please enter a valid email address")
