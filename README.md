# My Weather App
A simple web app that takes a city name from user inout using command line and output current weather in celcius, humidity and description for that city's weather. 

## Requirements 
Streamlit, requests, python-dotenv, OpenWeather API key 

## Run the app 
# create & activate a virtual env if you want (optional)
python -m venv .venv && source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate   
# install all dependencies 
pip install -r requirements.txt
# Run the app:
streamlit run app.py
