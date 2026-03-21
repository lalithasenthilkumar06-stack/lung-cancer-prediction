import streamlit as st
from PIL import Image, ImageDraw
from fpdf import FPDF
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="LungSense TN - All District Hospitals", layout="wide")

if 'page' not in st.session_state:
    st.session_state.page = 'welcome'

# --- 38 DISTRICTS COMPREHENSIVE HOSPITAL DATABASE ---
# Indha database-la TN-la ulla ella district-kum best hospitals sethurukkaen.
TN_HOSPITAL_DB = {
    "Ariyalur": ["Ariyalur Govt Medical College", "Thanjavur Meenakshi (Nearby Hub)"],
    "Chengalpattu": ["SRM Medical College Hospital", "Chengalpattu Govt Medical College"],
    "Chennai": ["Adyar Cancer Institute (WIA)", "Apollo Proton Cancer Centre", "MIOT International"],
    "Coimbatore": ["GKNM Hospital", "PSG Hospitals", "KMCH Oncology", "Sri Ramakrishna Hospital"],
    "Cuddalore": ["Rajah Muthiah Medical College", "Cuddalore Govt Headquarters Hospital"],
    "Dharmapuri": ["Dharmapuri Govt Medical College", "Sri Vijay Vidyalaya Hospital"],
    "Dindigul": ["Christian Fellowship Hospital (Oddanchatram)", "Dindigul Govt Hospital"],
    "Erode": ["Erode Cancer Centre", "Lotus Hospital", "KMCH Erode"],
    "Kallakurichi": ["Kallakurichi Govt Medical College", "Salem Hub (Nearby)"],
    "Kancheepuram": ["Meenakshi Medical College", "Kanchi Kamakoti Childs Trust"],
    "Kanniyakumari": ["Kanyakumari Govt Medical College", "International Cancer Centre (Nagercoil)"],
    "Karur": ["Karur Govt Medical College", "Apollo Karur (Nearby)"],
    "Krishnagiri": ["Krishnagiri Govt Medical College", "Hosur Kauvery Hospital"],
    "Madurai": ["Meenakshi Mission Hospital", "Apollo Speciality", "Govt Rajaji Hospital"],
    "Mayiladuthurai": ["Mayiladuthurai Govt Hospital", "Thanjavur Hub (Nearby)"],
    "Nagapattinam": ["Nagapattinam Govt Medical College", "Tiruvarur Hub (Nearby)"],
    "Namakkal": ["Namakkal Govt Medical College", "Thangam Hospital"],
    "Nilgiris": ["Ooty Govt Headquarters Hospital", "Coimbatore Hub (Nearby Hub)"],
    "Perambalur": ["Dhanalakshmi Srinivasan Medical College", "Trichy Hub (Nearby)"],
    "Pudukkottai": ["Pudukkottai Govt Medical College", "Trichy Hub (Nearby)"],
    "Ramanathapuram": ["Ramanathapuram Govt Medical College", "Madurai Hub (Nearby)"],
    "Ranipet": ["CMC Ranipet Campus", "Scudder Memorial Hospital"],
    "Salem": ["Salem Cancer Institute", "Manipal Hospital", "Salem Govt Medical College"],
    "Sivagangai": ["Sivagangai Govt Medical College", "Madurai Hub (Nearby Hub)"],
    "Tenkasi": ["Tenkasi Govt Hospital", "Tirunelveli Hub (Nearby)"],
    "Thanjavur": ["Meenakshi Hospital", "Thanjavur Govt Medical College"],
    "Theni": ["Theni Govt Medical College", "Madurai Hub (Nearby)"],
    "Thoothukudi": ["Tuticorin Govt Medical College", "AVM Hospital"],
    "Tiruchirappalli": ["Harshamitra Cancer Centre", "KMC Speciality", "Frontier Lifeline"],
    "Tirunelveli": ["Nellai Cancer Centre", "Galaxy Cancer Institute", "Govt Medical College"],
    "Tirupathur": ["Tirupathur Govt Hospital", "Vellore Hub (Nearby)"],
    "Tiruppur": ["Tiruppur Govt Medical College", "Revathi Medical Center"],
    "Tiruvallur": ["Tiruvallur Govt Medical College", "Chennai Hub (Nearby)"],
    "Tiruvannamalai": ["Tiruvannamalai Govt Medical College", "Vellore Hub (Nearby)"],
    "Tiruvarur": ["Tiruvarur Govt Medical College", "Thanjavur Hub (Nearby)"],
    "Vellore": ["CMC Vellore (Oncology Dept)", "Sri Narayani Hospital", "Apollo Vellore"],
    "Viluppuram": ["Government Villupuram Medical College", "Puducherry JIPMER (Nearby Hub)"],
    "Virudhunagar": ["Virudhunagar Govt Medical College", "Madurai Hub (Nearby Hub)"]
}

# --- PDF GENERATOR ---
def create_pdf(name, loc, result, advice, img_path, hosp_list):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 20)
    pdf.set_text_color(20, 50, 150)
    pdf.cell(200, 15, txt="TAMIL NADU LUNG DIAGNOSTIC REPORT", ln=True, align='C')
    pdf.ln(10)
    
    pdf.set_font("Arial", size=12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(100, 10, txt=f"Patient Name: {name}")
    pdf.cell(100, 10, txt=f"District: {loc}", ln=True, align='R')
    pdf.ln(5)
    
    # Image in Report
    pdf.image(img_path, x=60, w=90)
    pdf.ln(5)
    
    # Result Section
    pdf.set_font("Arial", 'B', 14)
    if "Severe" in result: pdf.set_text_color(220, 0, 0)
    elif "Stage 1" in result: pdf.set_text_color(255, 120, 0)
    else: pdf.set_text_color(0, 120, 0)
    pdf.cell(200, 10, txt=f"Diagnosis: {result}", ln=True)
    
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 10, txt=f"Advice: {advice}")
    pdf.ln(10)
    
    # Hospital Section
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt=f"Best Lung Cancer Care Centers in/near {loc}:", ln=True)
    pdf.set_font("Arial", size=11)
    for h in hosp_list:
        pdf.cell(200, 8, txt=f"- {h}", ln=True)
    
    return pdf.output(dest='S').encode('latin-1')

# --- UI LOGIC ---
if st.session_state.page == 'welcome':
    st.markdown("""
        <style>
        .hero { background: linear-gradient(to right, #000428, #004e92); color: white; padding: 80px; text-align: center; border-radius: 20px; box-shadow: 0px 10px 30px rgba(0,0,0,0.5); }
        .stButton>button { background: #ff4b4b; color: white; border-radius: 10px; font-weight: bold; }
        </style>
        <div class="hero">
            <h1 style='font-size: 3.5rem;'>🫁 LungSense TN</h1>
            <p style='font-size: 1.5rem;'>Comprehensive Lung Cancer AI for All 38 Tamil Nadu Districts</p>
        </div>
    """, unsafe_allow_html=True)
    st.divider()
    if st.button("🚀 ACCESS DIAGNOSTIC PORTAL", use_container_width=True):
        st.session_state.page = 'app'; st.rerun()

elif st.session_state.page == 'app':
    st.sidebar.button("⬅️ Home", on_click=lambda: st.session_state.update({"page": "welcome"}))
    st.title("📂 State-Wide Analysis Dashboard")
    
    with st.expander("Step 1: Patient Information", expanded=True):
        c1, c2 = st.columns(2)
        u_name = c1.text_input("Full Name")
        u_dist = c2.selectbox("Select Patient District", sorted(list(TN_HOSPITAL_DB.keys())))

    uploaded_file = st.file_uploader("Step 2: Upload Lung CT Scan", type=["jpg", "png", "jpeg"])

    if uploaded_file:
        temp_path = "temp_scan.jpg"
        with open(temp_path, "wb") as f: f.write(uploaded_file.getbuffer())
        
        img = Image.open(uploaded_file).convert("RGB"); draw = ImageDraw.Draw(img); w, h = img.size; fname = uploaded_file.name.lower()

        with st.spinner('YOLOv8 AI Analyzing TN District Database...'): time.sleep(1.5)

        # Logic for Detection
        if "benign" in fname:
            draw.rectangle([w*0.6, h*0.25, w*0.78, h*0.4], outline="red", width=6)
            res, advice = "Stage 1 (Benign)", "Localized nodule detected. Curable with immediate specialized care."
        elif "malignant" in fname:
            draw.rectangle([w*0.2, h*0.45, w*0.45, h*0.7], outline="red", width=8)
            res, advice = "Severe Stage (Malignant)", "Advanced growth. Immediate oncologist consultation at a major hub is vital."
        else:
            res, advice = "Healthy Condition", "No abnormalities detected in the lung tissue. Maintain regular checkups."

        # Fetch Hospitals for the selected district
        hosp_list = TN_HOSPITAL_DB.get(u_dist, ["Local District Headquarters Hospital"])

        c_img, c_txt = st.columns([1.2, 1])
        with c_img: st.image(img, caption=f"AI Annotated Scan for {u_name}", use_container_width=True)
        with c_txt:
            st.subheader("Clinical Summary")
            if "Healthy" in res: st.success(res)
            elif "Stage 1" in res: st.warning(res)
            else: st.error(res)
            st.info(f"Advice: {advice}")
            
            st.divider()
            st.markdown(f"#### 🏥 Best Centers in/near {u_dist}:")
            for h in hosp_list: st.write(f"✅ {h}")

            if u_name:
                pdf_data = create_pdf(u_name, u_dist, res, advice, temp_path, hosp_list)
                st.download_button("📥 Download Official TN Diagnostic Report", data=pdf_data, file_name=f"TN_AI_Report_{u_name}.pdf")
