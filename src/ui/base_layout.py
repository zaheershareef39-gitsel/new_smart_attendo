import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
                @keyframes gradientShift {
                    0%   { background-position: 0% 50%; }
                    50%  { background-position: 100% 50%; }
                    100% { background-position: 0% 50%; }
                }

                .stApp {
                    background: linear-gradient(135deg, #5865F2, #3b9eed, #63c5f5, #5865F2) !important;
                    background-size: 300% 300% !important;
                    animation: gradientShift 8s ease infinite !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  
                """
            ,unsafe_allow_html=True)
    
def style_background_dashboard():
    st.markdown("""
        <style>
                .stApp {
                    background: #E0E3FF !important;
                }
        </style>  
                """
            ,unsafe_allow_html=True)
    
    
def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

        @keyframes waveColor {
            0%   { background-position: 0% center; }
            50%  { background-position: 100% center; }
            100% { background-position: 0% center; }
        }

        @keyframes fadeSlideDown {
            from { opacity: 0; transform: translateY(-18px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        @keyframes btnPulse {
            0%   { box-shadow: 0 4px 15px rgba(88, 101, 242, 0.4); }
            50%  { box-shadow: 0 4px 25px rgba(88, 101, 242, 0.75); }
            100% { box-shadow: 0 4px 15px rgba(88, 101, 242, 0.4); }
        }

        @keyframes btnPulseSecondary {
            0%   { box-shadow: 0 4px 15px rgba(235, 69, 158, 0.4); }
            50%  { box-shadow: 0 4px 25px rgba(235, 69, 158, 0.75); }
            100% { box-shadow: 0 4px 15px rgba(235, 69, 158, 0.4); }
        }

        @keyframes btnPulseTertiary {
            0%   { box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3); }
            50%  { box-shadow: 0 4px 25px rgba(0, 0, 0, 0.6); }
            100% { box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3); }
        }
                
        /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                -webkit-background-clip: text !important;
                background-image: linear-gradient(90deg, #ffffff, #a8dff7, #ffffff, #63c5f5, #ffffff) !important;
                background-size: 300% auto !important;
                animation: waveColor 3s ease-in-out infinite, fadeSlideDown 0.7s ease both !important;
            }
                
            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
                color: #31333f !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                
            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                animation: btnPulse 2.5s ease-in-out infinite !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                animation: btnPulseSecondary 2.5s ease-in-out infinite !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                animation: btnPulseTertiary 2.5s ease-in-out infinite !important;
                }

            button:hover{
                transform: scale(1.05) translateY(-2px) !important;
                animation: none !important;
                }

        </style>  
                """
            ,unsafe_allow_html=True)