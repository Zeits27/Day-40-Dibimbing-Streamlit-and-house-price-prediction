import streamlit as st

def show():
    
    
    # Header dengan styling
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0;'>
        <h1 style='color: #1f77b4; font-size: 2.5rem; margin-bottom: 0.5rem;'>About Me</h1>
        <p style='color: #666; font-size: 1.2rem; font-style: italic;'> Currently diving deep into AI and software engineering, always curious and building.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Main profile section
    col1, col2 = st.columns([1, 2], gap="large")
    
    with col1:
        # Profile image with styling
        st.markdown("""
        <div style='text-align: center; padding: 1rem;'>
        """, unsafe_allow_html=True)
        
        st.image("https://via.placeholder.com/300x400", 
                caption="", 
                width=250)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
  
    
    with col2:
        # Name and title dengan styling yang lebih menarik
        st.markdown("### Nicholas Laurentius")
        st.markdown("""
        <div style='background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); 
                    color: white; padding: 1rem; border-radius: 10px; margin: 1rem 0;'>
            <h4 style='margin: 0; text-align: center;'>Computer Science major</h4>
        </div>
        """, unsafe_allow_html=True)
        
        # Bio section
        st.markdown("### 💭 About Me")
        st.text("""
       Currently diving deep into AI and software engineering, always curious and building
        """)
        
        # Education dengan icons dan styling
        st.markdown("### Education")
        st.markdown("""
        <div style='background-color: #666; padding: 1rem; border-radius: 8px; margin: 0.5rem 0;'>
            <strong>Computer Science undergraduate/strong><br>
            <span>Binus University • 2023-now • GPA: 3.76/4.0</span>
        </div>
        <div style='background-color: #666; padding: 1rem; border-radius: 8px; margin: 0.5rem 0;'>
            <strong>🎯 Bootcamp AI & Machine Learning</strong><br>
            <span>Dibimbing.id • 2025-now •</span>
        </div>
        """, unsafe_allow_html=True)
        
    
    
    st.markdown("---")
    
    # Skills section dengan progress bars
    st.markdown("### 🛠️ Keahlian Teknis")
    
    # Programming Languages
    prog_col1, prog_col2, prog_col3 = st.columns(3)
    
    with prog_col1:
        st.markdown("####  Programming")
        

        st.text("C")
        st.text("C++")
        st.text("Java")
        st.text("JavaScript")
        st.text("Python")
        st.text("HTML")
        st.text("CSS")
    
    with prog_col2:
        st.markdown("#### Framework")
        
        st.text("Flask")
        st.text("Flutter")
        st.text("React")
        st.text("Tailwind CSS")
    

    
    with prog_col3:
        st.markdown("#### Tools")
        
        st.subheader("Tools")
        st.text("Git")
        st.text("Postman")
        st.text("Supabase")
    
    st.markdown("---")

    
    # Contact section dengan styling menarik
    st.markdown("### 📞 Let's Connect!")
    
    contact_col1, contact_col2, contact_col3, contact_col4 = st.columns(4)
    
    with contact_col1:
        st.markdown("""
        <div style='text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 10px; color: white;'>
            <h4>📧</h4>
            <p style='margin: 0;'>Email</p>
            <small>email.nick2702@gmail.com</small>
        </div>
        """, unsafe_allow_html=True)
    
    with contact_col2:
        st.markdown("""
        <div style='text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 10px; color: white;'>
            <h4>💼</h4>
            <p style='margin: 0;'>LinkedIn</p>
            <small>
                <a href="https://www.linkedin.com/in/laurentius-nicholas-b76089297/" 
                style="color: white; text-decoration: none;">
               Laurentius Nicholas
                </a>
            </small>
        </div>
        """, unsafe_allow_html=True)
    
    with contact_col3:
        st.markdown("""
        <div style='text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 10px; color: white;'>
            <h4>🐱</h4>
            <p style='margin: 0;'>GitHub</p>
            <small>github.com/zeits27</small>
        </div>
        """, unsafe_allow_html=True)

    
    