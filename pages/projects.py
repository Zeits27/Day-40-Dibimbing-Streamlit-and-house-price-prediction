import streamlit as st

def show():
    """Halaman proyek"""
    st.header("My Project")
    
    
    projects = [
        {
            "title": "Asphatl",
            "description": "A remake of the website Asphalt",
            "tech_stack": ["css", "JavaScript", "html"],
            "github_link": "https://github.com/Zeits27/Project-HCI",
            "image": "assets/asphalt.png"
        },
        {
            "title": "Song recomendation",
            "description": "An AI for song recomendation with input of your own",
            "tech_stack": ["Flask", "Python", "Flutter"],
            "github_link": "https://github.com/Zeits27/Machine-Learning-Project-Flutter",
            "image": "assets/songrec.png"
        },
        {
            "title": "Eduverse",
            "description": "An education website with open library and classes",
            "tech_stack": ["React", "Flask", "Supabase"],
            "github_link": "https://github.com/Zeits27/Project-SE",
            "image": "assets/eduverse.png"
        }
    ]
    
    for i, project in enumerate(projects):
        with st.container():
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.image(project["image"], caption=f"Preview {project['title']}", use_container_width=True)
            
            with col2:
                st.subheader(project["title"])
                st.write(project["description"])
                
                st.write("**Tech Stack:**")
                tech_badges = " ".join([f"`{tech}`" for tech in project["tech_stack"]])
                st.markdown(tech_badges)
                
                col_github, col_details = st.columns(2)
                with col_github:
                    if st.button(f"🔗 GitHub", key=f"github_{i}"):
                        st.write(f"GitHub: {project['github_link']}")
                
             
            
            if i < len(projects) - 1:
                st.divider()