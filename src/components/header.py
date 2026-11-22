import streamlit as st


def header_home():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; gap:0.5rem; margin:1.5rem 0 2rem">
            <img src='{logo_url}' style='height:88px;' />
            <h1 style='text-align:center; color:#000000; margin:0'>SNAP<br/>CLASS</h1>
        </div>   
                
                """, unsafe_allow_html=True)


def header_dashboard():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    
    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:center; gap:10px; margin-bottom:1rem">
            <img src='{logo_url}' style='height:85px;' />
            <h2 style='text-align:left; color:#000000; margin:0'>SNAP<br/>CLASS</h2>
        </div>   
                
                """, unsafe_allow_html=True)
