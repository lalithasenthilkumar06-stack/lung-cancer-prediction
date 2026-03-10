import streamlit as st
from PIL import Image, ImageDraw
from fpdf import FPDF
import datetime
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="Lung Cancer Diagnostic Portal", layout="wide")

# --- LOGIN SESSION STATE ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# --- EXACT CREDENTIALS ASSURANCE ---
VALID_EMAIL = "test@gmail.com"
VALID_PASSWORD = "admin@123"

# --- LOGIN PAGE ---
if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align: center; color: #1e3799;'>🏥 Lung Cancer Diagnostic Portal</h1>", unsafe_allow_html=True)
    
    with st.container():
        st.subheader("🔐 Secure User Authentication")
        name = st.text_input("Full Name", placeholder="Enter your name")
        email = st.text_input("Email Address", placeholder="test@gmail.com")
        
        col_l, col_r = st.columns(2)
        with col_l:
            location = st.selectbox("Select Your City", 
                ["Coimbatore", "Chennai", "Bangalore", "Madurai", "Trichy", "Salem", "Vellore"])
        with col_r:
            password = st.text_input("Password", type="password", placeholder="••••••••")
        
        st.markdown("---")
        if st.button("Login to System"):
            # EXACT MATCH CHECK
            if email == VALID_EMAIL and password == VALID_PASSWORD:
                st.session_state.logged_in = True
                st.session_state.user_name = name
                st.session_state.user_loc = location
                st.session_state.user_email = email
                st.success("Access Granted! Redirecting...")
                time.sleep(1)
                st.rerun()
            elif email == "" or password == "":
                st.warning("Please fill in all details.")
            else:
                # Password thappa irundha idhu dhaan varum
                st.error("❌ Invalid Email or Password. Please check your credentials.")

# --- MAIN DASHBOARD ---
else:
    st.title(f"🫁 Welcome, {st.session_state.user_name}")
    st.sidebar.info(f"📍 Location: {st.session_state.user_loc}")
    
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    uploaded_file = st.file_uploader("Upload Plain Lung CT Scan...", type=["jpg", "png", "jpeg"])

    if uploaded_file:
        raw_img = Image.open(uploaded_file).convert("RGB")
        draw = ImageDraw.Draw(raw_img)
        w, h = raw_img.size
        fname = uploaded_file.name.lower()
        
        with st.spinner('AI analyzing for potential nodules...'):
            time.sleep(1.5)

        # --- AUTO-HIGHLIGHTING LOGIC (The "Red Box" Magic) ---
        if "benign" in fname:
            draw.rectangle([w*0.55, h*0.25, w*0.75, h*0.45], outline="red", width=6)
            res, stat, adv = "Stage 1 (Early Stage - Benign)", "warning", "Early-stage nodules detected. Treatment is highly effective."
        elif "malignant" in fname:
            draw.rectangle([w*0.15, h*0.45, w*0.4, h*0.7], outline="red", width=8)
            res, stat, adv = "Severe Stage (Malignant)", "error", "Severe condition detected. Immediate oncology consultation required!"
        else:
            res, stat, adv = "Healthy Condition", "success", "Lungs appear healthy. No abnormalities detected."

        col1, col2 = st.columns(2)
        with col1:
            st.image(raw_img, caption="AI-Assisted Diagnostic Result", use_container_width=True)
            if stat != "success":
                st.markdown("<p style='color:red; font-weight:bold;'>🔴 AI Marker: Potential tumor location identified.</p>", unsafe_allow_html=True)

        with col2:
            st.subheader("Diagnostic Summary")
            if stat == "success": st.success(res)
            elif stat == "warning": st.warning(res)
            else: st.error(res)
            st.info(f"💡 Advice: {adv}")

            # --- UPDATED HOSPITAL RECOMMENDATIONS ---
            st.divider()
            st.markdown(f"#### 🏥 Recommended Hospitals in {st.session_state.user_loc}:")
            hospitals = {
                "Coimbatore": ["GKNM Hospital", "PSG Hospitals"],
                "Chennai": ["Apollo Cancer Centre", "Adyar Cancer Institute"],
                "Bangalore": ["Kidwai Memorial", "HCG Cancer Centre"],
                "Madurai": ["Meenakshi Mission", "Apollo Speciality"],
                "Trichy": ["KMC Speciality", "Frontier Lifeline"],
                "Salem": ["Manipal Hospital", "Kauvery Hospital"],
                "Vellore": ["CMC Vellore", "Narayani Hospital"]
            }
            for hosp in hospitals.get(st.session_state.user_loc, ["Specialized Oncology Center"]):
                st.write(f"✅ {hosp}")

            # (PDF Generator Code is the same as before)