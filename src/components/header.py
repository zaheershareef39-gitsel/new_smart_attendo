import streamlit as st

def header_home():
    logo_url = "https://play-lh.googleusercontent.com/QBaNHoOtqreimIDKfcFGMKg2GfuJnHXbOvQFwEm2hb19MwaseGFGadyLKqJ6udYYxQ=w240-h480-rw"
    st.markdown(f"""
    <h1 style="text-align: center; color: rgb(224, 227, 255);">Attendo</h1>
    <h2 style="text-align: center; color: rgba(224, 227, 255, 0.85); font-family: 'Climate Crisis', sans-serif; font-size: 1.4rem; line-height: 1.2; margin-top: 0.3rem;">
        Smart Attendance,<br>Effortless Tracking.
    </h2>
""", unsafe_allow_html=True)
    

def header_dashboard():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    
    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:center; gap:10px">
            <img src='{logo_url}' style='height:85px;' />
            <h2 style='text-align:left; color:#5865F2'>Attendo</h2>
        </div>   
                
                """, unsafe_allow_html=True)
    