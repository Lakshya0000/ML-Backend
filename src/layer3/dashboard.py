import streamlit as st
import sys
import os
import networkx as nx
import matplotlib.pyplot as plt

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.layer1.ingestion import vet_input
from src.layer1.forensic import ForensicAnalyzer
from src.layer1.scoring import calculate_integrity_score
from src.layer1.deepfake import DeepfakeDetector
from src.layer2.network import NetworkAnalyzer
from src.layer2.fusion import calculate_risk_index
from src.layer3.reporting import generate_stix_report

# Initialize Analyzers
@st.cache_resource
def load_analyzers():
    return ForensicAnalyzer(), NetworkAnalyzer(), DeepfakeDetector()

forensic_analyzer, network_analyzer, deepfake_detector = load_analyzers()

st.set_page_config(page_title="AI Forensic & Network Analysis", layout="wide")

st.title("🛡️ AI Forensic & Network Analysis System")

# Sidebar for Navigation
page = st.sidebar.selectbox("Choose Analysis Type", ["Text Analysis", "Deepfake Video Analysis"])

if page == "Text Analysis":
    st.header("Phase 1: Text Forensic Detection")
    
    input_text = st.text_area("Enter Text to Analyze:", height=150)
    
    if st.button("Analyze Text"):
        if input_text:
            # 1. Ingestion
            valid, msg, cleaned = vet_input(input_text)
            if not valid:
                st.error(msg)
            else:
                st.success(msg)
                
                # 2. Forensic Analysis
                with st.spinner("Running Forensic Analysis..."):
                    # SynthID Check
                    synthid_detected = forensic_analyzer.check_synthid(cleaned)
                    
                    # AI Detection (Ensemble)
                    ai_prob, entropy, stylometry = forensic_analyzer.detect_ai_generated(cleaned)
                    
                    # Scoring
                    integrity_score = calculate_integrity_score(ai_prob, entropy, stylometry, synthid_detected)
                
                # Display Results
                col1, col2, col3 = st.columns(3)
                col1.metric("Integrity Score (0-100)", f"{integrity_score:.1f}", delta_color="inverse")
                col2.metric("AI Probability", f"{ai_prob:.2%}")
                col3.metric("Entropy", f"{entropy:.2f}")
                
                st.subheader("Stylometry Metrics")
                st.json(stylometry)
                
                if synthid_detected:
                    st.warning("⚠️ SynthID Watermark Detected!")
                
                # Phase 2: Network Analysis
                st.header("Phase 2: Network Propagation & Risk")
                
                with st.spinner("Simulating Propagation..."):
                    graph = network_analyzer.build_graph()
                    infected = network_analyzer.simulate_propagation()
                    viral_potential = network_analyzer.calculate_viral_potential(infected)
                    
                    risk_index = calculate_risk_index(integrity_score, viral_potential)
                
                col1, col2 = st.columns(2)
                col1.metric("Viral Potential", f"{viral_potential:.1f}")
                col2.metric("Incident Risk Index", f"{risk_index:.1f}", delta_color="inverse")
                
                # Visualization
                st.subheader("Propagation Graph")
                fig, ax = plt.subplots()
                pos = nx.spring_layout(graph)
                nx.draw(graph, pos, ax=ax, node_size=50, node_color=['red' if n in infected else 'blue' for n in graph.nodes()])
                st.pyplot(fig)
                
                # Phase 3: Reporting
                st.header("Phase 3: Reporting")
                stix_json = generate_stix_report(cleaned, integrity_score, risk_index, viral_potential)
                st.download_button("Download STIX Report", stix_json, file_name="report.json", mime="application/json")

elif page == "Deepfake Video Analysis":
    st.header("Deepfake Video Detection")
    
    video_file = st.file_uploader("Upload Video", type=['mp4', 'mov', 'avi'])
    
    if video_file:
        # Save temp file
        with open("temp_video.mp4", "wb") as f:
            f.write(video_file.getbuffer())
        
        if st.button("Analyze Video"):
            with st.spinner("Analyzing Audio-Visual Alignment..."):
                score, msg = deepfake_detector.detect_deepfake_video("temp_video.mp4")
            
            st.metric("Deepfake Probability", f"{score:.2%}")
            st.info(msg)
            
            if score > 0.5:
                st.error("High probability of Deepfake!")
            else:
                st.success("Likely Real Video")
