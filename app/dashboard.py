import streamlit as st
import requests
from PIL import Image
import io

st.set_page_config(
    page_title="Smart Fishery - Disease Detector",
    page_icon="🐟",
    layout="wide"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #262730;
        color: white;
        border: 1px solid #464b5d;
    }
    .stButton>button:hover {
        border: 1px solid #00d4ff;
        color: #00d4ff;
    }
    .prediction-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #161b22;
        border: 1px solid #30363d;
        text-align: center;
    }
    .status-healthy { color: #23d160; font-weight: bold; }
    .status-warning { color: #ff3860; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

st.title("🐟 Smart Fishery: Fish Disease Detector")
st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.header("Upload Fish Image")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded Image', use_container_width=True)
        
        if st.button("Analyze Image"):
            with st.spinner('Analyzing...'):
                # Prepare file for API
                img_byte_arr = io.BytesIO()
                image.save(img_byte_arr, format='JPEG')
                img_byte_arr = img_byte_arr.getvalue()
                
                files = {'file': ('image.jpg', img_byte_arr, 'image/jpeg')}
                
                try:
                    # Pointing to local FastAPI
                    response = requests.post("http://localhost:8000/predict", files=files)
                    if response.status_code == 200:
                        result = response.json()
                        st.session_state['result'] = result
                    else:
                        st.error("Error connecting to Detection API")
                except Exception as e:
                    st.error(f"Error: {e}")

with col2:
    st.header("Analysis Results")
    if 'result' in st.session_state:
        res = st.session_state['result']
        label = res['prediction']
        conf = res['confidence'] * 100
        
        status_class = "status-healthy" if label == "Healthy" else "status-warning"
        
        st.markdown(f"""
            <div class="prediction-card">
                <h3>Detected Status</h3>
                <h1 class="{status_class}">{label}</h1>
                <p>Confidence: <b>{conf:.2f}%</b></p>
            </div>
        """, unsafe_allow_html=True)
        
        if label != "Healthy":
            st.warning(f"Attention: {label} symptoms detected. Please check the aquarium environment and isolate the infected fish.")
        else:
            st.success("The fish appears to be healthy!")
            
        st.info("Note: This is an AI-assisted detection. For critical cases, consult a veterinarian.")
    else:
        st.info("Upload and analyze an image to see the results here.")

st.markdown("---")
st.markdown("Developed for **Smart Fishery Indonesia**")
