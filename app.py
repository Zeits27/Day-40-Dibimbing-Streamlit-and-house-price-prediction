import streamlit as st

# Import semua halaman
from pages import about, projects, predict, visualization

# Page configuration
st.set_page_config(
    page_title="My Portfolio with Streamlit",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Navigation
st.sidebar.title("📋 Navigasi Portfolio")
st.sidebar.markdown("---")

page_options = [
    "About Me", 
    "Project", 
    "Model Prediction", 
    "Visualization",
]

selected_page = st.sidebar.selectbox("Pilih Halaman:", page_options, index=0)


# Routing ke halaman yang dipilih

if selected_page == "About Me":
    about.show()
elif selected_page == "Project":
    projects.show()
elif selected_page == "Model Prediction":
    predict.show()
elif selected_page == "Visualization":
    visualization.show()

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**Laurentius Nicholas**")
