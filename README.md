# Travel Chatbot — PySpark + Streamlit

A smart chatbot that helps users explore travel destinations, hotels, and flights around the world.
Built using PySpark for structured data processing and Streamlit for an interactive chat-style web interface.

# Features

-Ask about destinations, hotels, or flights
-PySpark-powered DataFrame backend
-Includes India + Global destinations
-Detects intents from natural language queries

# Project Structure

travel-chatbot/
│
├── app.py # Streamlit chat UI
│
└── src/
├── data_loader.py # Creates PySpark DataFrame with travel data
├── chatbot.py # NLP + logic for chatbot response
├── intents.py # Keywords for intents & destinations
└── **init**.py

# Requirements

Component Recommended Version
Python 3.10 or 3.11 ✅ (⚠️ Avoid 3.12+ or 3.13 due to PySpark issues)
Java JDK 17 (Eclipse Adoptium recommended)
Streamlit 1.36+
PySpark 3.5.1
FindSpark 2.0.1

# Installation Guide

1️⃣ Install Python 3.10 or 3.11

Download from the official Python site:
👉 https://www.python.org/downloads/

⚠️ During installation, check “Add Python to PATH”.

2️⃣ Install Java JDK 17

Download from Eclipse Adoptium (Temurin):
👉 https://adoptium.net/temurin/releases/?version=17

Then, set environment variables:

setx JAVA_HOME "C:\Program Files\Eclipse Adoptium\jdk-17.0.16.8-hotspot"
setx PATH "%JAVA_HOME%\bin;%PATH%"

3️⃣ Clone or Download the Project
git clone https://github.com/your-username/travel-chatbot.git
cd travel-chatbot

If you downloaded a ZIP, extract it and open the folder in VS Code.

4️⃣ Create a Virtual Environment
python -m venv venv
venv\Scripts\activate

5️⃣ Install Dependencies
pip install streamlit pyspark findspark

(Optional but recommended:)

pip install pandas numpy

💻 Running the Chatbot

From the root folder:

streamlit run app.py

You should see output like:

You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501

Open that link in your browser — the chatbot will appear with a chat-style interface.

# Example Queries

Example User Query Chatbot Response
“Tell me about Paris” “Paris — The city of light, known for art and culture.”
“List hotels in Goa” “🏨 Here are some top hotels in Goa: Taj Exotica, Leela Goa…”
“Show me flights to Tokyo” “✈️ Available flights to Tokyo include Japan Airlines…”
🔧 Troubleshooting
❌ Error: UnsupportedClassVersionError

→ You’re using wrong Java version.
✅ Fix: Install JDK 17 and update your JAVA_HOME.

❌ Error: Unable to create process using "C:\Python313..."

→ Streamlit is still using your old Python 3.13 installation.
✅ Fix:

where streamlit
pip uninstall streamlit
pip install streamlit

Make sure you’re inside the virtual environment with Python 3.10 or 3.11.

❌ SparkSession Not Found

→ Your Java path isn’t configured correctly.
✅ Fix: Recheck your JAVA_HOME path and restart VS Code.

# Author

Fenil Shilodre
Built with ❤️ using Python, PySpark, and Streamlit
"# Travel-chatbot" 
