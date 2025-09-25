import streamlit as st
import requests
from datetime import datetime
import json

class AdvancedChatbotFeatures:
    def __init__(self):
        self.global_websites_db = {
            "egletr.com": {
                "category": "Technology Solutions",
                "services": ["Web Development", "Digital Marketing", "E-commerce"],
                "technologies": ["React", "Node.js", "Python", "AWS"],
                "contact": "Professional technology services provider"
            },
            "github.com": {
                "category": "Developer Platform",
                "purpose": "Code repository and collaboration",
                "features": ["Version control", "Issue tracking", "CI/CD", "Code review"]
            },
            "stackoverflow.com": {
                "category": "Q&A Platform",
                "purpose": "Programming help and solutions",
                "community": "50+ million developers worldwide"
            },
            "medium.com": {
                "category": "Publishing Platform",
                "purpose": "Technical articles and tutorials",
                "audience": "Developers and tech professionals"
            }
        }
    
    def get_comprehensive_website_info(self, website):
        website = website.lower().replace("www.", "")
        if website in self.global_websites_db:
            return self.global_websites_db[website]
        
        # Fallback for unknown websites
        return {
            "status": "Information not available",
            "suggestion": "Please provide more details or check the website directly"
        }
    
    def generate_portfolio_code(self, portfolio_type):
        templates = {
            "react_portfolio": """
// React Portfolio Component
import React from 'react';
import './Portfolio.css';

const Portfolio = () => {
  const projects = [
    {
      title: "E-commerce Website",
      tech: ["React", "Node.js", "MongoDB"],
      demo: "https://demo-link.com",
      github: "https://github.com/username/project"
    }
  ];

  return (
    <div className="portfolio">
      <header>
        <h1>Your Name</h1>
        <p>Full Stack Developer</p>
      </header>
      <section className="projects">
        {projects.map((project, index) => (
          <div key={index} className="project-card">
            <h3>{project.title}</h3>
            <div className="tech-stack">
              {project.tech.map(tech => <span key={tech}>{tech}</span>)}
            </div>
            <div className="links">
              <a href={project.demo}>Live Demo</a>
              <a href={project.github}>GitHub</a>
            </div>
          </div>
        ))}
      </section>
    </div>
  );
};

export default Portfolio;
            """,
            "python_portfolio": """
# Python Portfolio Generator
import streamlit as st

def create_portfolio():
    st.title("Data Scientist Portfolio")
    
    # About section
    st.header("About Me")
    st.write("Experienced data scientist with expertise in ML and analytics")
    
    # Projects section
    st.header("Projects")
    
    projects = [
        {
            "name": "Sales Prediction Model",
            "description": "ML model for forecasting sales using time series",
            "tech": ["Python", "Scikit-learn", "Pandas"],
            "accuracy": "94%"
        },
        {
            "name": "Customer Segmentation",
            "description": "K-means clustering for customer analysis",
            "tech": ["Python", "Matplotlib", "Seaborn"],
            "insights": "5 distinct customer segments identified"
        }
    ]
    
    for project in projects:
        with st.expander(project["name"]):
            st.write(project["description"])
            st.write(f"Technologies: {', '.join(project['tech'])}")
            if "accuracy" in project:
                st.metric("Model Accuracy", project["accuracy"])

if __name__ == "__main__":
    create_portfolio()
            """
        }
        
        return templates.get(portfolio_type, "Portfolio template not found")
    
    def solve_complex_problems(self, problem_category, specific_issue):
        solutions = {
            "streamlit_deployment": {
                "heroku": """
# Heroku Deployment Steps
1. Create Procfile:
   web: sh setup.sh && streamlit run app.py

2. Create setup.sh:
   mkdir -p ~/.streamlit/
   echo "[server]" > ~/.streamlit/config.toml
   echo "port = $PORT" >> ~/.streamlit/config.toml
   echo "enableCORS = false" >> ~/.streamlit/config.toml

3. Deploy:
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
                """,
                "streamlit_cloud": """
# Streamlit Cloud Deployment
1. Push code to GitHub
2. Connect GitHub repo to Streamlit Cloud
3. Configure environment variables if needed
4. Deploy automatically on push
                """
            },
            "api_integration": {
                "rest_api": """
import requests
import streamlit as st

def fetch_api_data(url, headers=None):
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code}")
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")
    return None

# Usage in Streamlit
api_url = "https://api.example.com/data"
data = fetch_api_data(api_url)
if data:
    st.json(data)
                """
            }
        }
        
        if problem_category in solutions and specific_issue in solutions[problem_category]:
            return solutions[problem_category][specific_issue]
        
        return "Please provide more specific details about your problem."

def advanced_chatbot_interface():
    st.set_page_config(page_title="Advanced AI Chatbot", layout="wide")
    
    st.title("🚀 Advanced AI Chatbot Features")
    
    features = AdvancedChatbotFeatures()
    
    tab1, tab2, tab3, tab4 = st.tabs(["🌐 Website Intel", "📁 Portfolio Generator", "🔧 Problem Solver", "💡 AI Assistant"])
    
    with tab1:
        st.header("Global Website Intelligence")
        website_input = st.text_input("Enter website (e.g., egletr.com, github.com):")
        
        if st.button("Analyze Website"):
            if website_input:
                info = features.get_comprehensive_website_info(website_input)
                st.json(info)
                
                # Additional insights
                if website_input.lower() == "egletr.com":
                    st.info("💡 Egletr.com specializes in modern web solutions and digital transformation services.")
    
    with tab2:
        st.header("Portfolio Code Generator")
        portfolio_type = st.selectbox("Select Portfolio Type:", ["react_portfolio", "python_portfolio"])
        
        if st.button("Generate Portfolio Code"):
            code = features.generate_portfolio_code(portfolio_type)
            language = "javascript" if "react" in portfolio_type else "python"
            st.code(code, language=language)
    
    with tab3:
        st.header("Complex Problem Solver")
        col1, col2 = st.columns(2)
        
        with col1:
            problem_category = st.selectbox("Problem Category:", ["streamlit_deployment", "api_integration"])
        with col2:
            if problem_category == "streamlit_deployment":
                specific_issue = st.selectbox("Deployment Platform:", ["heroku", "streamlit_cloud"])
            else:
                specific_issue = st.selectbox("API Type:", ["rest_api"])
        
        if st.button("Get Solution"):
            solution = features.solve_complex_problems(problem_category, specific_issue)
            st.code(solution, language="bash" if "deployment" in problem_category else "python")
    
    with tab4:
        st.header("AI Assistant Chat")
        
        # Chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat messages
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask anything about coding, portfolios, or websites..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Generate response
            with st.chat_message("assistant"):
                response = generate_ai_response(prompt)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})

def generate_ai_response(prompt):
    prompt_lower = prompt.lower()
    
    if "portfolio" in prompt_lower:
        return "Portfolio banane ke liye: 1) Real projects showcase karein 2) Clean UI/UX design 3) Live demos include karein 4) GitHub links provide karein 5) Contact information clear rakhein"
    
    elif "streamlit" in prompt_lower:
        return "Streamlit ke saath powerful web apps banayein: 1) Interactive dashboards 2) ML model deployment 3) Data visualization 4) Real-time analytics 5) Easy deployment options"
    
    elif "egletr" in prompt_lower:
        return "Egletr.com ek comprehensive technology platform hai jo modern web development, digital marketing, aur e-commerce solutions provide karta hai. Ye latest technologies use karta hai."
    
    elif "coding" in prompt_lower or "programming" in prompt_lower:
        return "Coding problems solve karne ke liye: 1) Problem ko clearly samjhein 2) Step-by-step approach 3) Clean code likhein 4) Testing zaruri hai 5) Documentation maintain karein"
    
    else:
        return "Main aapki har technical problem solve kar sakta hun! Portfolio development, Streamlit apps, coding solutions, aur global websites ke bare mein detailed information provide kar sakta hun."

if __name__ == "__main__":
    advanced_chatbot_interface()