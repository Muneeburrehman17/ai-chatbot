import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("All requirements installed successfully!")
    except subprocess.CalledProcessError:
        print("Error installing requirements. Please install manually.")

def run_basic_chatbot():
    """Run the basic AI chatbot"""
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "ai_chatbot.py"])
    except KeyboardInterrupt:
        print("\nChatbot stopped by user")
    except Exception as e:
        print(f"Error running chatbot: {e}")

def run_advanced_chatbot():
    """Run the advanced AI chatbot"""
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "advanced_features.py"])
    except KeyboardInterrupt:
        print("\nAdvanced chatbot stopped by user")
    except Exception as e:
        print(f"Error running advanced chatbot: {e}")

def main():
    print("Powerful AI Chatbot Launcher")
    print("=" * 40)
    
    while True:
        print("\nSelect an option:")
        print("1. Install Requirements")
        print("2. Run Basic Chatbot")
        print("3. Run Advanced Chatbot")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            print("\nInstalling requirements...")
            install_requirements()
        
        elif choice == "2":
            print("\nStarting Basic AI Chatbot...")
            print("Opening in browser at: http://localhost:8501")
            run_basic_chatbot()
        
        elif choice == "3":
            print("\nStarting Advanced AI Chatbot...")
            print("Opening in browser at: http://localhost:8501")
            run_advanced_chatbot()
        
        elif choice == "4":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()