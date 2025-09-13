import streamlit as st
from pages.carbon_footprint import show_page as cf_show
from pages.green_alternatives import show_page as ga_show
from pages.about import show_page as ab_show

st.set_page_config(
    page_title="Green AI Agri App",
    page_icon="🌍",
    layout="wide"
)

page = st.sidebar.selectbox("Navigation", ["Carbon Footprint", "Green Alternatives", "Advanced Visualizations", "About"])

if page == "Carbon Footprint":
    cf_show()
elif page == "Green Alternatives":
    ga_show()
elif page == "Advanced Visualizations":
    from pages.advanced_visualizations import show_page as av_show
    av_show()
elif page == "About":
    ab_show()
