import streamlit as st
import requests
import json
from datetime import datetime
import pandas as pd

class PowerfulAIChatbot:
    def __init__(self):
        self.knowledge_base = {
            "portfolio_tips": {
                "web_development": ["React.js projects", "Node.js backends", "Database integration", "Responsive design"],
                "data_science": ["Machine learning models", "Data visualization", "Statistical analysis", "Python/R projects"],
                "mobile_apps": ["Flutter/React Native", "iOS/Android native", "Cross-platform solutions"],
                "design": ["UI/UX projects", "Graphic design", "Prototyping tools", "User research"]
            },
            "coding_solutions": {
                "python": ["Data structures", "Algorithms", "Web scraping", "API development"],
                "javascript": ["DOM manipulation", "Async programming", "Frameworks", "Node.js"],
                "streamlit": ["Interactive dashboards", "Data apps", "ML model deployment", "Custom components"]
            },
            "websites_info": {
                "egletr.com": {
                    "description": "Technology and digital solutions platform",
                    "services": ["Web development", "Digital marketing", "E-commerce solutions"],
                    "technologies": ["Modern web frameworks", "Cloud hosting", "Database management"]
                },
                "global_websites": {
                    "github.com": "Code repository and collaboration platform",
                    "stackoverflow.com": "Programming Q&A community",
                    "medium.com": "Publishing platform for developers",
                    "dev.to": "Developer community and articles"
                }
            }
        }
    
    def get_portfolio_advice(self, field):
        if field.lower() in self.knowledge_base["portfolio_tips"]:
            return self.knowledge_base["portfolio_tips"][field.lower()]
        return ["Focus on real projects", "Show problem-solving skills", "Include live demos", "Document your process"]
    
    def solve_coding_problem(self, language, problem_type):
        solutions = {
            "python_data_analysis": """
import pandas as pd
import matplotlib.pyplot as plt

def analyze_data(df):
    summary = df.describe()
    df.plot(kind='hist')
    plt.show()
    return summary
            """,
            "streamlit_dashboard": """
import streamlit as st
import plotly.express as px

st.title("Interactive Dashboard")
data = st.file_uploader("Upload CSV")
if data:
    df = pd.read_csv(data)
    fig = px.scatter(df, x=df.columns[0], y=df.columns[1])
    st.plotly_chart(fig)
            """,
            "javascript_api": """
async function fetchData(url) {
    try {
        const response = await fetch(url);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error:', error);
    }
}
            """
        }
        key = f"{language}_{problem_type}"
        return solutions.get(key, "Please provide more specific details about your problem.")
    
    def get_website_info(self, website):
        if website.lower() == "egletr.com":
            return self.knowledge_base["websites_info"]["egletr.com"]
        elif website in self.knowledge_base["websites_info"]["global_websites"]:
            return {"description": self.knowledge_base["websites_info"]["global_websites"][website]}
        return {"description": "Website information not available in current database"}

def main():
    st.set_page_config(page_title="Powerful AI Chatbot", page_icon="🤖", layout="wide")
    
    st.title("🤖 Powerful AI Chatbot")
    st.markdown("### Portfolio, Coding, Streamlit aur Global Websites Expert")
    
    chatbot = PowerfulAIChatbot()
    
    # Sidebar for different functionalities
    st.sidebar.title("Select Service")
    service = st.sidebar.selectbox(
        "Choose what you need help with:",
        ["Portfolio Advice", "Coding Solutions", "Streamlit Projects", "Website Information", "General Chat"]
    )
    
    if service == "Portfolio Advice":
        st.header("📁 Portfolio Development Advice")
        field = st.selectbox("Select your field:", ["web_development", "data_science", "mobile_apps", "design"])
        
        if st.button("Get Advice"):
            advice = chatbot.get_portfolio_advice(field)
            st.success("Portfolio Tips:")
            for tip in advice:
                st.write(f"• {tip}")
    
    elif service == "Coding Solutions":
        st.header("💻 Coding Problem Solver")
        col1, col2 = st.columns(2)
        
        with col1:
            language = st.selectbox("Programming Language:", ["python", "javascript", "streamlit"])
        with col2:
            problem_type = st.selectbox("Problem Type:", ["data_analysis", "dashboard", "api"])
        
        if st.button("Get Solution"):
            solution = chatbot.solve_coding_problem(language, problem_type)
            st.code(solution, language=language if language != "streamlit" else "python")
    
    elif service == "Streamlit Projects":
        st.header("🚀 Streamlit Project Ideas")
        project_ideas = [
            "Interactive Data Dashboard",
            "Machine Learning Model Deployment",
            "Financial Portfolio Tracker",
            "Social Media Analytics Tool",
            "Real-time Stock Price Monitor",
            "Weather Forecast App",
            "Task Management System",
            "E-commerce Analytics Dashboard"
        ]
        
        selected_project = st.selectbox("Choose a project idea:", project_ideas)
        
        if st.button("Get Project Code"):
            if "Dashboard" in selected_project:
                st.code("""
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Interactive Dashboard")
uploaded_file = st.file_uploader("Choose a CSV file")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)
    
    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns
    if len(numeric_columns) >= 2:
        x_axis = st.selectbox("X-axis", numeric_columns)
        y_axis = st.selectbox("Y-axis", numeric_columns)
        
        fig = px.scatter(df, x=x_axis, y=y_axis)
        st.plotly_chart(fig)
                """, language="python")
    
    elif "Machine Learning" in selected_project:
        st.code("""
import streamlit as st
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

st.title("ML Model Deployment")

# Load pre-trained model
@st.cache_resource
def load_model():
    # Replace with your model loading logic
    return RandomForestClassifier()

model = load_model()

# Input features
feature1 = st.number_input("Feature 1")
feature2 = st.number_input("Feature 2")
feature3 = st.number_input("Feature 3")

if st.button("Predict"):
    prediction = model.predict([[feature1, feature2, feature3]])
    st.success(f"Prediction: {prediction[0]}")
                """, language="python")
    
    elif service == "Website Information":
        st.header("🌐 Website Information")
        website = st.text_input("Enter website name (e.g., egletr.com):")
        
        if st.button("Get Info") and website:
            info = chatbot.get_website_info(website)
            st.json(info)
    
    else:  # General Chat
        st.header("💬 General Chat")
        user_question = st.text_area("Ask me anything about coding, portfolios, or websites:")
        
        if st.button("Get Answer") and user_question:
            # Simple keyword-based responses
            if "portfolio" in user_question.lower():
                st.write("Portfolio banane ke liye: Real projects dikhayein, GitHub profile maintain karein, aur live demos include karein.")
            elif "streamlit" in user_question.lower():
                st.write("Streamlit ke saath interactive web apps banayein. Data visualization aur ML model deployment ke liye perfect hai.")
            elif "egletr" in user_question.lower():
                st.write("Egletr.com ek technology platform hai jo web development aur digital solutions provide karta hai.")
            else:
                st.write("Main aapki coding, portfolio, aur website related har problem solve kar sakta hun. Specific question puchiye!")
    
    # Footer
    st.markdown("---")
    st.markdown("**Developed by Powerful AI Chatbot** | Supports Portfolio, Coding, Streamlit & Global Websites")

if __name__ == "__main__":
    main()