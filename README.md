# My Weather App
A simple web app that takes a city name from user inout using command line and output current weather in celcius, humidity and description for that city's weather. 

## Requirements 
Streamlit, requests, python-dotenv, OpenWeather API key 

## How to run the app: 
### 1. create & activate a virtual env if you want (optional)
python -m venv .venv 

source .venv/bin/activate   # macOS/Linux
.\.venv\Scripts\Activate.ps1    # Windows PowerShell

### 2. install all dependencies 
pip install -r requirements.txt
### 3. run the app:
streamlit run weather_app.py

## Python version used 
Python 3.10.0
