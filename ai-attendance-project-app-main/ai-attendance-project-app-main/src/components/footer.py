import base64
from pathlib import Path
import streamlit as st


def _get_logo_base64():
    # Landing page ke static/img folder se aapki nayi image load karega
    current_dir = Path(__file__).resolve().parent
    img_path = current_dir.parents[3] / "ai-attendance-project-landing-main" / "static" / "img" / "apnacollege.png"
    
    if img_path.exists():
        img_bytes = img_path.read_bytes()
        encoded = base64.b64encode(img_bytes).decode()
        return f"data:image/png;base64,{encoded}"
    return ""


def footer_home():
    logo_url = _get_logo_base64()
    
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:white;"> Created with ❤️ by </p>  
        <img src='{logo_url}' style='max-height:25px' />
        </div>
                
                """, unsafe_allow_html=True)


def footer_dashboard():
    logo_url = _get_logo_base64()
    
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:black;"> Created with ❤️ by </p>  
        <img src='{logo_url}' style='max-height:25px' />
        </div>
                
                """, unsafe_allow_html=True)